import re

class LinkParser:
    def __init__(self, link: str):
        self.link = link

    def isValidUrl(self) -> bool: 
        return bool(re.match(
    r'^(https?://)?([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}([/?#].*)?$',
    self.link
))
    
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
            "nb_star": self.link.count("*"),
            "nb_colon": self.link.count(":"),
            "nb_comma": self.link.count(","),
            "nb_semicolumn": self.link.count(";"),
            "nb_dollar": self.link.count("$"),
            "nb_space": self.link.count(" "),
            "nb_www": self.link.lower().count("www"),
            "nb_com": self.link.lower().count(".com"),
            "nb_dslash": self.link.count("//"),
            "http_in_path": int("http" in self.link.split("//")[-1]),
            "https_token": int("https" in self.link.split("//")[-1]),
            "ratio_digits_url": sum(c.isdigit() for c in self.link) / len(self.link) if len(self.link) > 0 else 0,
            "punycode": int("xn--" in self.link),
            "port": int(bool(re.search(r":\d{1,5}", self.link))),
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
            parsed_data["nb_star"],
            parsed_data["nb_colon"],
            parsed_data["nb_comma"],
            parsed_data["nb_semicolumn"],
            parsed_data["nb_dollar"],
            parsed_data["nb_space"],
            parsed_data["nb_www"],
            parsed_data["nb_com"],
            parsed_data["nb_dslash"],
            parsed_data["http_in_path"],
            parsed_data["https_token"],
            parsed_data["ratio_digits_url"],
            parsed_data["punycode"],
            parsed_data["port"],
        ]