import os
import yaml


class BundleService:
    """
    Service class for listing inventory bundles and their metadata.

    Usage:
        service = BundleService("/source/inventories/bundles")
        bundles = service.list_bundles("workstations")
    """

    def __init__(self, base_path: str):
        self.base_path = base_path

    def list_bundles(self, kind: str) -> dict:
        """
        List all bundles of one kind with their metadata.

        Args:
            kind (str): Bundle directory below the base path (e.g. 'servers', 'workstations').

        Returns:
            dict: Sorted dictionary of bundles keyed by bundle name.
        """
        kind_path = os.path.join(self.base_path, kind)
        bundles = {}

        for bundle_name in sorted(os.listdir(kind_path)):
            inventory_path = os.path.join(kind_path, bundle_name, "inventory.yml")
            if not os.path.isfile(inventory_path):
                continue

            with open(inventory_path, "r", encoding="utf-8") as file:
                inventory = yaml.safe_load(file)["all"]

            meta = inventory["vars"]["infinito"]["bundle"]
            bundles[bundle_name] = {
                "title": meta["title"],
                "description": meta["description"],
                "icon": meta["logo"]["class"],
                "roles": sorted(inventory["children"] or []),
                "path": os.path.join(kind_path, bundle_name),
            }

        return bundles
