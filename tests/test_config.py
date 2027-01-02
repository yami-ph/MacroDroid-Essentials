import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_json(relative_path):
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))

class ConfigTests(unittest.TestCase):
    def test_capability_modes_are_complete(self):
        data = load_json("config/capabilities.json")
        modes = data["accessMethods"]
        self.assertEqual(set(modes), {"standard", "shizuku", "root"})
        self.assertTrue(modes["shizuku"]["recommended"])
        self.assertFalse(modes["shizuku"]["rootRequired"])
        self.assertTrue(modes["root"]["rootRequired"])

    def test_secrets_are_never_enabled(self):
        data = load_json("config/capabilities.json")
        self.assertFalse(data["safety"]["storeCredentials"])
        self.assertTrue(data["safety"]["backupBeforeChanges"])

    def test_wizard_assets_exist(self):
        for rel in ("wizard/index.html", "wizard/wizard.js", "wizard/styles.css"):
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_app_configuration_manifest_is_manual_and_safe(self):
        data = load_json("config/app-configuration.json")
        self.assertEqual(data["target"]["compatibility"]["recommendedMinimumMajor"], 6)
        self.assertFalse(data["target"]["compatibility"]["proRequired"])
        self.assertTrue(data["principles"]["manualReviewRequired"])
        self.assertFalse(data["principles"]["automaticPermissionGranting"])
        self.assertFalse(data["principles"]["automaticAccountConfiguration"])
        item_ids = [item["id"] for section in data["sections"] for item in section["items"]]
        self.assertEqual(len(item_ids), len(set(item_ids)))
        self.assertIn("backup_export", item_ids)
        self.assertIn("backup_verify", item_ids)

    def test_macro_droid_compatibility_is_version_6_plus_without_pro_requirement(self):
        capabilities = load_json("config/capabilities.json")
        app = load_json("config/app-configuration.json")
        globals_manifest = load_json("config/global-variables.json")
        self.assertEqual(capabilities["macroDroidCompatibility"]["recommendedMinimumMajor"], 6)
        self.assertFalse(capabilities["macroDroidCompatibility"]["proRequired"])
        self.assertFalse(app["target"]["compatibility"]["proRequired"])
        self.assertFalse(globals_manifest["target"]["compatibility"]["proRequired"])
        for relative in ("README.md", "docs/APP-AND-GLOBAL-SETUP.md", "wizard/wizard.js"):
            content = (ROOT / relative).read_text(encoding="utf-8")
            self.assertNotIn("6." + "4.3", content)

    def test_integrations_manifest_is_safe_and_complete(self):
        data = load_json("config/integrations.json")
        integration_ids = {item["id"] for item in data["integrations"]}
        self.assertEqual(integration_ids, {"email", "cloud_storage", "plugins", "webhooks"})
        self.assertEqual(data["compatibility"]["recommendedMinimumMajor"], 6)
        self.assertFalse(data["compatibility"]["proRequired"])
        self.assertFalse(data["principles"]["storeCredentialsInManifest"])
        self.assertFalse(data["principles"]["storeCredentialsInSetupProfile"])
        self.assertFalse(data["principles"]["exportPopulatedSecrets"])
        self.assertTrue(data["principles"]["requireTlsForRemoteConnections"])
        email = next(item for item in data["integrations"] if item["id"] == "email")
        self.assertIn("OAuth", email["authentication"]["preferred"])
        self.assertTrue(email["providerGuides"])

    def test_android_capability_matrix_covers_api_29_to_36(self):
        data = load_json("config/android-capabilities.json")
        api_levels = [api for entry in data["entries"] for api in entry["apiLevels"]]
        self.assertEqual(api_levels, list(range(29, 37)))
        by_android = {entry["android"]: " ".join(entry["focus"]) for entry in data["entries"]}
        self.assertIn("POST_NOTIFICATIONS", by_android["13"])
        self.assertIn("SCHEDULE_EXACT_ALARM", by_android["14"])
        self.assertIn("foreground services", by_android["15"])
        self.assertTrue(data["rules"])

    def test_shizuku_and_xiaomi_guides_are_present(self):
        shizuku = (ROOT / "docs/SHIZUKU.md").read_text(encoding="utf-8")
        xiaomi = (ROOT / "docs/XIAOMI-HYPEROS.md").read_text(encoding="utf-8")
        self.assertIn("Android 11 and newer", shizuku)
        self.assertIn("after each device reboot", shizuku)
        self.assertIn("Autostart", xiaomi)
        self.assertIn("screen has been off", xiaomi)

    def test_inventory_schema_is_privacy_minimized(self):
        schema = load_json("config/device-inventory.schema.json")
        self.assertEqual(schema["properties"]["inventoryType"]["const"], "macrodroid-device-inventory")
        global_properties = schema["properties"]["globals"]["items"]["properties"]
        self.assertEqual(set(global_properties), {"name", "type"})
        device_properties = schema["properties"]["device"]["properties"]
        self.assertNotIn("serialNumber", device_properties)
        self.assertNotIn("androidId", device_properties)
        self.assertNotIn("accountEmail", schema["properties"]["macroDroid"]["properties"])
        self.assertTrue((ROOT / "docs/INVENTORY.md").is_file())

    def test_macro_dependency_manifest_has_safe_order_and_categories(self):
        data = load_json("config/macro-dependencies.json")
        self.assertEqual(data["status"], "draft-needs-device-verification")
        self.assertFalse(data["safety"]["deviceImportVerified"])
        self.assertTrue(data["safety"]["macroExportsSchemaValidated"])
        macros = data["macros"]
        self.assertEqual(len(macros), 7)
        self.assertTrue(all(macro["category"] for macro in macros))
        order = [item["id"] for item in data["importOrder"]]
        self.assertLess(order.index("shared-global-foundation"), order.index("05-master-automation-controller"))
        self.assertLess(order.index("05-master-automation-controller"), order.index("01-battery-monitor"))
        self.assertLess(order.index("06-notification-manager"), order.index("03-security-monitor"))
        globals_manifest = load_json("config/global-variables.json")
        self.assertEqual({item["name"] for item in data["globalCoverage"]}, {item["name"] for item in globals_manifest["variables"]})
        security = next(item for item in macros if item["id"] == "03-security-monitor")
        self.assertTrue(security["reviewItems"])

    def test_all_macro_exports_are_dependency_validated(self):
        data = load_json("config/macro-dependencies.json")
        self.assertEqual(len(data["macros"]), 7)
        self.assertTrue(all(m["exportValidated"] for m in data["macros"]))
        self.assertTrue(data["safety"]["macroExportsSchemaValidated"])
        self.assertFalse(data["safety"]["deviceImportVerified"])

    def test_network_monitor_declares_network_type_read(self):
        data = load_json("config/macro-dependencies.json")
        macro = next(m for m in data["macros"]
                     if m["id"] == "02-network-monitor")
        self.assertNotIn("g_network_type", macro["reads"])
        self.assertIn("g_network_type", macro["writes"])

    def test_security_monitor_requires_both_control_switches(self):
        data = load_json("config/macro-dependencies.json")
        macro = next(m for m in data["macros"]
                     if m["id"] == "03-security-monitor")
        self.assertIn("g_master_enabled", macro["reads"])
        self.assertIn("g_security_enabled", macro["reads"])
        self.assertIn("g_notifications_enabled", macro["reads"])

    def test_security_notifications_are_independent_of_optional_toggle(self):
        data = load_json("config/macro-dependencies.json")
        coverage = {v["name"]: v for v in data["globalCoverage"]}
        self.assertEqual(
            coverage["g_notifications_enabled"]["readBy"], ["03-security-monitor", "04-security-escalation", "07-backup-manager"]
        )

    def test_shared_globals_match_expected_contract(self):
        data = load_json("config/global-variables.json")
        variables = data["variables"]
        self.assertEqual(len(variables), 16)
        self.assertEqual(len({v["name"] for v in variables}), 16)
        by_name = {v["name"]: v for v in variables}
        reserved = {"g_battery_saver_active", "g_last_alert_time", "g_last_backup_time", "g_automation_status"}
        self.assertEqual({name for name, item in by_name.items() if item["status"] == "reserved"}, reserved)
        self.assertTrue(all(item["status"] == "active" for name, item in by_name.items() if name not in reserved))
        self.assertIn("do not create them until an enabled feature requires them", data["importPolicy"]["reservedVariablePolicy"])
        self.assertTrue(data["importPolicy"]["neverOverwriteExistingValues"])
        self.assertTrue(data["importPolicy"]["neverChangeExistingTypes"])
        self.assertTrue(data["importPolicy"]["requireConflictReview"])
        by_name = {v["name"]: v for v in variables}
        self.assertEqual((by_name["g_master_enabled"]["type"], by_name["g_master_enabled"]["default"]), ("Boolean", True))
        self.assertEqual((by_name["g_network_type"]["type"], by_name["g_network_type"]["default"]), ("String", "Unknown"))
        self.assertEqual((by_name["g_last_alert_time"]["type"], by_name["g_last_alert_time"]["default"]), ("Integer", 0))
        self.assertEqual((by_name["g_automation_status"]["type"], by_name["g_automation_status"]["default"]), ("String", "Normal"))
        self.assertIn("trailing slash", by_name["default_path"]["purpose"])

    def test_wizard_exposes_manifest_review_and_safe_export(self):
        html = (ROOT / "wizard/index.html").read_text(encoding="utf-8")
        js = (ROOT / "wizard/wizard.js").read_text(encoding="utf-8")
        for marker in ("appTasks", "globalRows", "ackGlobals", "integrationTasks", "inventoryTasks"):
            self.assertIn(marker, html)
        for name, _, _ in [
            ("g_master_enabled", "Boolean", "true"),
            ("g_security_enabled", "Boolean", "true"),
            ("g_notifications_enabled", "Boolean", "true"),
            ("g_battery_saver_active", "Boolean", "false"),
            ("g_charging", "Boolean", "false"),
            ("g_wifi_connected", "Boolean", "false"),
            ("g_network_type", "String", "Unknown"),
            ("g_last_alert_time", "Integer", "0"),
            ("g_last_backup_time", "Integer", "0"),
            ("g_last_security_event", "String", ""),
            ("g_automation_status", "String", "Normal"),
            ("g_mobile_data_enabled", "Boolean", "false"),
            ("g_network_available", "Boolean", "false"),
            ("public_ip", "String", "Unavailable"),
            ("default_path", "String", ""),
            ("g_speech_muted", "Boolean", "false"),
        ]:
            self.assertIn(name, js)
        self.assertIn("globalConflictsReviewed:true", js)
        self.assertIn("completedAppConfigurationTasks", js)
        self.assertIn("completedIntegrationTasks", js)
        self.assertIn("completedInventoryTasks", js)
        self.assertIn('inventorySchema:"device-inventory-schema@1"', js)
        self.assertIn('integrations:"macrodroid-integrations-baseline@1"', js)
        self.assertNotIn("licensed as intended", js)
        self.assertIn('recommendedMacroDroid:"6+"', js)
        self.assertIn("version 6 or newer", js)

    def test_exported_global_snapshots_match_manifest_defaults(self):
        manifest = load_json("config/global-variables.json")
        expected = {item["name"]: item for item in manifest["variables"]}
        type_codes = {"Boolean": 0, "Integer": 1, "String": 2, "Decimal": 3, "Dictionary": 4}
        value_fields = {"Boolean": "m_booleanValue", "Integer": "m_intValue", "String": "m_stringValue", "Decimal": "m_decimalValue"}
        paths = sorted((ROOT / "macros/exports").glob("*.macro"))
        paths += sorted((ROOT / "action-blocks/exports").glob("*.ablock"))
        self.assertEqual(len(paths), 13)
        for path in paths:
            export = json.loads(path.read_text(encoding="utf-8"))
            for variable in export.get("globalVariables", []):
                name = variable.get("m_name")
                self.assertIn(name, expected, f"{path.name}: undeclared global {name}")
                contract = expected[name]
                self.assertEqual(variable.get("m_type"), type_codes[contract["type"]])
                if contract["type"] in value_fields:
                    self.assertEqual(variable.get(value_fields[contract["type"]]), contract["default"], f"{path.name}: {name}")

    def test_security_exports_keep_email_addresses_as_placeholders(self):
        for relative in (
            "macros/exports/03_-_Security_Monitor.macro",
            "macros/exports/04_-_Security_Escalation.macro",
        ):
            export = json.loads((ROOT / relative).read_text(encoding="utf-8"))
            actions = export["macro"]["m_actionList"]
            email_actions = [
                action for action in actions
                if "m_emailAddress" in action or "m_fromEmailAddress" in action
            ]
            self.assertEqual(len(email_actions), 1, relative)
            self.assertEqual(email_actions[0].get("m_fromEmailAddress"), "[SENDER_EMAIL]")
            self.assertEqual(email_actions[0].get("m_emailAddress"), "[RECIPIENT_EMAIL]")

    def test_backup_manager_notification_matches_export_destination(self):
        export = json.loads((ROOT / "macros/exports/07_-_Backup_Manager.macro").read_text(encoding="utf-8"))
        actions = export["macro"]["m_actionList"]
        exports = [a for a in actions if a.get("m_classType") == "ExportMacrosAction"]
        self.assertEqual(len(exports), 1)
        self.assertEqual(exports[0].get("m_fileName"), "MacroDroid_Backup_{year}{month_digit}{dayofmonth}-{hour_0}{minute}")
        notifications = [a.get("m_notificationText", "") for a in actions]
        self.assertTrue(any("Backups" in value for value in notifications))
        self.assertFalse(any("Download" in value for value in notifications))

    def test_action_block_exports_match_embedded_macro_dependencies(self):
        block_paths = sorted((ROOT / "action-blocks/exports").glob("*.ablock"))
        self.assertEqual(len(block_paths), 6)
        dependencies = load_json("config/macro-dependencies.json")
        coverage = {item["name"]: item for item in dependencies["actionBlockCoverage"]}
        self.assertEqual(len(coverage), 6)
        standalone = {}
        for path in block_paths:
            block = json.loads(path.read_text(encoding="utf-8"))["macro"]
            guid = str(block["m_GUID"])
            self.assertNotIn(guid, standalone)
            standalone[guid] = block["m_name"]
            self.assertIn(block["m_name"], coverage)
            self.assertEqual(coverage[block["m_name"]]["guid"], guid)
            self.assertEqual(coverage[block["m_name"]]["file"], str(path.relative_to(ROOT)))

        self.assertEqual(set(standalone.values()), set(coverage))
        for path in (ROOT / "macros/exports").glob("*.macro"):
            macro = json.loads(path.read_text(encoding="utf-8"))["macro"]
            embedded = {str(block["m_GUID"]): block for block in macro.get("exportedActionBlocks", [])}
            for action in macro.get("m_actionList", []):
                if action.get("m_classType") == "ActionBlockAction":
                    guid = str(action["actionBlockId"])
                    self.assertIn(guid, embedded, path.name)
                    self.assertIn(guid, standalone, path.name)
                    self.assertEqual(embedded[guid]["m_name"], action["actionBlockName"])

    def test_exported_local_variable_snapshots_are_neutral(self):
        paths = list((ROOT / "macros/exports").glob("*.macro")) + list((ROOT / "action-blocks/exports").glob("*.ablock"))
        fields = {0: ("m_booleanValue", False), 1: ("m_intValue", 0), 2: ("m_stringValue", ""), 3: ("m_decimalValue", 0)}
        def inspect(node, source):
            if isinstance(node, dict):
                values = node.get("localVariables")
                if isinstance(values, list):
                    for variable in values:
                        if variable.get("m_name") == "folder_name":
                            self.assertEqual(variable.get("m_stringValue"), "Backups", source)
                        elif variable.get("m_type") in fields:
                            field, expected = fields[variable["m_type"]]
                            self.assertEqual(variable.get(field), expected, f"{source}: {variable.get('m_name')}")
                        elif variable.get("m_type") == 4:
                            self.assertEqual(variable.get("dictionary", {}).get("entries", []), [], source)
                for value in node.values():
                    inspect(value, source)
            elif isinstance(node, list):
                for value in node:
                    inspect(value, source)
        for path in paths:
            inspect(json.loads(path.read_text(encoding="utf-8")), path.name)

    def test_public_exports_contain_no_personal_email_or_ipv4_values(self):
        paths = list((ROOT / "macros/exports").glob("*.macro")) + list((ROOT / "action-blocks/exports").glob("*.ablock"))
        for path in paths:
            content = path.read_text(encoding="utf-8")
            self.assertNotRegex(content, r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", path.name)
            self.assertNotRegex(content, r"(?<!\d)(?:\d{1,3}\.){3}\d{1,3}(?!\d)", path.name)

    def test_security_and_backup_macros_are_disabled_by_default(self):
        for filename in ("03_-_Security_Monitor.macro", "04_-_Security_Escalation.macro", "07_-_Backup_Manager.macro"):
            export = json.loads((ROOT / "macros/exports" / filename).read_text(encoding="utf-8"))
            self.assertFalse(export["macro"]["m_enabled"], filename)

if __name__ == "__main__":
    unittest.main()
