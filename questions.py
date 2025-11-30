QUESTIONS = [
    {
        "id": "seed_digital",
        "text": "Is your seed phrase stored anywhere in digital form (photo, notes app, email, cloud, screenshot, etc.)?",
        "options": ["yes", "no"],
        "risk_points": {
            "yes": 70,
            "no": 0
        }
    },

    {
        "id": "seed_backup",
        "text": "Do you have at least one backup of your seed phrase (paper, metal, etc.)?",
        "options": ["no_backup", "one_backup", "two_or_more"],
        "risk_points": {
            "no_backup": 40,
            "one_backup": 10,
            "two_or_more": 0
        }
    },

    {
        "id": "seed_and_wallet_together",
        "text": "Is your seed phrase stored in the same physical place as your hardware wallet?",
        "options": ["yes", "no"],
        "risk_points": {
            "yes": 25,
            "no": 0
        }
    },

    {
        "id": "passphrase_usage",
        "text": "Do you use a BIP39 passphrase (25th word) on your main cold storage?",
        "options": ["no_large_holdings", "no_small_holdings", "yes"],
        "risk_points": {
            "no_large_holdings": 25,
            "no_small_holdings": 10,
            "yes": 0
        }
    },

    {
        "id": "firmware_update",
        "text": "When was the last time you updated your hardware wallet firmware?",
        "options": ["never_or_dont_know", "more_than_one_year", "less_than_one_year"],
        "risk_points": {
            "never_or_dont_know": 15,
            "more_than_one_year": 10,
            "less_than_one_year": 0
        }
    },

    {
        "id": "hot_wallet_balance",
        "text": "Roughly how much value do you keep in hot wallets (mobile/desktop, always online)?",
        "options": ["more_than_5000", "between_500_and_5000", "less_than_500", "none"],
        "risk_points": {
            "more_than_5000": 50,
            "between_500_and_5000": 20,
            "less_than_500": 5,
            "none": 0
        }
    },

    {
        "id": "multisig_usage",
        "text": "For your main long-term holdings, do you use multisig?",
        "options": ["single_sig_gt_1btc", "single_sig_le_1btc", "multisig"],
        "risk_points": {
            "single_sig_gt_1btc": 20,
            "single_sig_le_1btc": 10,
            "multisig": 0
        }
    },

    {
        "id": "backup_locations",
        "text": "Are your backups stored in different physical locations (e.g., different houses/cities)?",
        "options": ["same_location", "two_locations", "three_or_more"],
        "risk_points": {
            "same_location": 15,
            "two_locations": 5,
            "three_or_more": 0
        }
    },

    {
        "id": "who_knows",
        "text": "How many people in your real life know you own a significant amount of Bitcoin?",
        "options": ["many_people", "few_trusted", "almost_nobody"],
        "risk_points": {
            "many_people": 30,
            "few_trusted": 10,
            "almost_nobody": 0
        }
    },

    {
        "id": "home_security",
        "text": "How secure is the place where you store your seed and hardware wallet?",
        "options": ["low_security", "normal_security", "high_security"],
        "risk_points": {
            "low_security": 20,
            "normal_security": 10,
            "high_security": 0
        }
    }
]
