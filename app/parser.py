import re

class LinkParser:
    def __init__(self, link: str):
        self.link = link

    def parseLink(self) -> dict:
        return {
            "length_url": len(self.link),
            "length_hostname": len(self.link.split("//")[-1].split("/")[0]),
            "ip": int(bool(re.search(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", self.link))),
            "nb_dots": self.link.count("."),
            "nb_hyphens": self.link.count("-"),
            "nb_at": self.link.count("@"),
            "nb_qm": self.link.count("?"),
            "nb_and": self.link.count("&"),
            "nb_or": self.link.count("|"),
            "nb_eq": self.link.count("="),
            "nb_underscore": self.link.count("_"),
            "nb_tilde": self.link.count("~"),
            "nb_percent": self.link.count("%"),
            "nb_slash": self.link.count("/"),
        }
    def createInput(self) -> list:
        parsed_data = self.parseLink()
        return [
            parsed_data["length_url"],
            parsed_data["length_hostname"],
            parsed_data["ip"],
            parsed_data["nb_dots"],
            parsed_data["nb_hyphens"],
            parsed_data["nb_at"],
            parsed_data["nb_qm"],
            parsed_data["nb_and"],
            parsed_data["nb_or"],
            parsed_data["nb_eq"],
            parsed_data["nb_underscore"],
            parsed_data["nb_tilde"],
            parsed_data["nb_percent"],
            parsed_data["nb_slash"],
        ]