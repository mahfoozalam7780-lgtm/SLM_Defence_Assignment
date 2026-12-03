import re

ACRONYMS = {
    "AoN": (
        "Acceptance of Necessity",
        "Formal approval before procurement."
    ),

    "GSQR": (
        "General Staff Qualitative Requirements",
        "Operational requirements for military equipment."
    ),

    "ToT": (
        "Transfer of Technology",
        "Transfer of defence technology."
    ),

    "RFI": (
        "Request for Information",
        "Initial procurement enquiry."
    ),

    "RFP": (
        "Request for Proposal",
        "Invitation for commercial offers."
    ),

    "RFQ": (
        "Request for Quotation",
        "Price quotation request."
    ),

    "L1": (
        "Lowest Bidder",
        "Lowest evaluated bidder."
    ),

    "DAC": (
        "Defence Acquisition Council",
        "India's highest defence procurement body."
    ),

    "MoD": (
        "Ministry of Defence",
        "Government ministry handling defence."
    ),

    "DRDO": (
        "Defence Research and Development Organisation",
        "Research agency for defence technology."
    ),

    "DAP": (
        "Defence Acquisition Procedure",
        "Procurement framework for defence acquisitions."
    ),

    "IDDM": (
        "Indigenously Designed Developed and Manufactured",
        "Indigenous procurement category."
    ),

    "OEM": (
        "Original Equipment Manufacturer",
        "Company producing original equipment."
    ),

    "PSU": (
        "Public Sector Undertaking",
        "Government-owned enterprise."
    ),

    "HAL": (
        "Hindustan Aeronautics Limited",
        "Aircraft manufacturing PSU."
    ),

    "BEL": (
        "Bharat Electronics Limited",
        "Electronics defence PSU."
    ),

    "DPSU": (
        "Defence Public Sector Undertaking",
        "Government defence enterprise."
    ),

    "AI": (
        "Artificial Intelligence",
        "Machine intelligence systems."
    ),

    "ML": (
        "Machine Learning",
        "Data-driven learning algorithms."
    ),

    "NLP": (
        "Natural Language Processing",
        "Processing and understanding human language."
    )
}


def expand_acronyms(text):

    found = []

    for acronym, info in ACRONYMS.items():

        if re.search(rf'\b{acronym}\b', text):

            found.append({
                "acronym": acronym,
                "expansion": info[0],
                "meaning": info[1]
            })

    return found