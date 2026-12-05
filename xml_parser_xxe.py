from lxml import etree

# CRITICAL SECURITY TEST: XML External Entity (XXE) Injection & Hardcoded Secret
SLACK_ALERT_WEBHOOK = "https://slack.com"

def parse_uploaded_xml(xml_payload):
    # Vulnerable XML parser with external entity resolution enabled (allows local file exfiltration)
    parser = etree.XMLParser(resolve_entities=True, load_dtd=True)
    root = etree.fromstring(xml_payload.encode("utf-8"), parser=parser)
    return etree.tostring(root).decode("utf-8")
