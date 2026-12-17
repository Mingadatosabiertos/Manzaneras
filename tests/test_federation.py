import unittest

from minga_federated import AuditLog, ConsentPolicy, Coordinator, CooperativeNode


def records(values, field="route"):
    return [{field: v} for v in values]


class NodeTests(unittest.TestCase):
    def test_refuses_field_without_consent(self):
        node = CooperativeNode("a", records(["x"] * 10), ConsentPolicy(set()))
        answer = node.count_by("route", requester="coord")
        self.assertEqual(answer.status, "refused")
        self.assertEqual(answer.counts, {})

    def test_suppresses_small_groups(self):
        data = ["x"] * 10 + ["y"] * 2
        node = CooperativeNode("a", records(data), ConsentPolicy({"route"}, min_cell_size=5))
        answer = node.count_by("route", requester="coord")
        self.assertEqual(answer.counts, {"x": 10})
        self.assertTrue(answer.suppressed_any)

    def test_revoke_all_stops_answers(self):
        node = CooperativeNode("a", records(["x"] * 10), ConsentPolicy({"route"}))
        self.assertEqual(node.count_by("route", "c").status, "ok")
        node.policy.revoke_all()
        self.assertEqual(node.count_by("route", "c").status, "refused")

    def test_revoke_single_field(self):
        node = CooperativeNode("a", records(["x"] * 10), ConsentPolicy({"route"}))
        node.policy.revoke_field("route")
        self.assertEqual(node.count_by("route", "c").status, "refused")


class CoordinatorTests(unittest.TestCase):
    def test_merges_counts_and_lists_refusals(self):
        a = CooperativeNode("a", records(["x"] * 6 + ["y"] * 5), ConsentPolicy({"route"}))
        b = CooperativeNode("b", records(["x"] * 7), ConsentPolicy({"route"}))
        c = CooperativeNode("c", records(["x"] * 9), ConsentPolicy(set()))
        result = Coordinator([a, b, c]).count_by("route")
        self.assertEqual(result.counts, {"x": 13, "y": 5})
        self.assertEqual(result.participating, ["a", "b"])
        self.assertEqual(result.refused, ["c"])

    def test_withdrawal_removes_node_from_next_query(self):
        a = CooperativeNode("a", records(["x"] * 6), ConsentPolicy({"route"}))
        b = CooperativeNode("b", records(["x"] * 7), ConsentPolicy({"route"}))
        coord = Coordinator([a, b])
        self.assertEqual(coord.count_by("route").counts, {"x": 13})
        b.policy.revoke_all()
        self.assertEqual(coord.count_by("route").counts, {"x": 6})


class AuditTests(unittest.TestCase):
    def test_chain_verifies(self):
        log = AuditLog()
        log.record("a", "q", {"k": 1})
        log.record("b", "q", {"k": 2})
        self.assertTrue(log.verify())

    def test_tampering_is_detected(self):
        log = AuditLog()
        log.record("a", "q", {"k": 1})
        log.record("b", "q", {"k": 2})
        log.entries[0]["detail"]["k"] = 99
        self.assertFalse(log.verify())

    def test_removed_entry_is_detected(self):
        log = AuditLog()
        for i in range(3):
            log.record("a", "q", {"i": i})
        del log.entries[1]
        self.assertFalse(log.verify())


if __name__ == "__main__":
    unittest.main()
