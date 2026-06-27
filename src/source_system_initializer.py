from pathlib import Path
import random
import numpy as np
import pandas as pd
from faker import Faker

# ============================================================
# SOURCE SYSTEM INITIALIZER
# Phase 2: Source Data Reconstruction & De-identified Sample Dataset
# ============================================================

fake = Faker("en_US")
random.seed(42)
np.random.seed(42)

BASE = Path("data/source_systems")

EXTRACT_DATE = "2026-06-01"
START_DATE = "2023-01-01"
END_DATE = "2026-06-01"

folders = [
    "drchrono",
    "billing_platform",
    "idr_tracking",
    "collector_workqueue",
    "google_ads",
    "meta_ads",
    "bing_ads",
    "crm",
    "call_center",
    "finance",
    "reference",
]

for folder in folders:
    (BASE / folder).mkdir(parents=True, exist_ok=True)

# ============================================================
# REALISTIC SAMPLE SIZES
# ============================================================

N_PATIENTS = 8237
N_DUPLICATE_PATIENTS = 247
N_APPOINTMENTS = 31417
N_PROVIDER_COUNT = 31
N_COLLECTOR_COUNT = 17
N_CALLS = 45182
N_LEADS = 6731
N_IDR_SAMPLE = 3589
N_COLLECTOR_SAMPLE = 12687


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def realistic_money(low, high):
    value = round(random.uniform(low, high), 2)

    cents = int(round((value - int(value)) * 100))
    if cents in [0, 10, 20, 25, 50, 75]:
        value += random.choice([0.13, 0.27, 0.41, 0.63, 0.89])

    return round(value, 2)


def realistic_count(low, high):
    value = random.randint(low, high)

    while str(value).endswith("0"):
        value = random.randint(low, high)

    return value


def random_date():
    return fake.date_between(
        start_date=pd.to_datetime(START_DATE),
        end_date=pd.to_datetime(END_DATE),
    )


def messy_text(value):
    return random.choice([
        value,
        value.upper(),
        value.lower(),
        f" {value} ",
    ])


def messy_phone():
    phone = fake.numerify("###-###-####")
    return random.choice([
        phone,
        phone.replace("-", ""),
        f"({phone[:3]}) {phone[4:7]}-{phone[8:]}",
        f"+1 {phone}",
        f" {phone} ",
        None if random.random() < 0.03 else phone,
    ])


def messy_payer_name(payer_name):
    mapping = {
        "Aetna": ["Aetna", "AETNA", "aetna", "Aetna Health", "Aetna PPO"],
        "UnitedHealthcare": ["UnitedHealthcare", "UHC", "United Health Care", "UNITEDHEALTHCARE", "United HC"],
        "Blue Cross Blue Shield": ["Blue Cross Blue Shield", "BCBS", "BLUE CROSS", "BlueCross", "BCBS NY"],
        "Medicare": ["Medicare", "MEDICARE", "Medicare NY", "CMS Medicare"],
        "Medicaid": ["Medicaid", "MEDICAID", "NY Medicaid", "Medicaid Managed Care"],
        "Workers Comp": ["Workers Comp", "WC", "Workers Compensation", "WORKERS COMP"],
        "No Fault": ["No Fault", "NF", "No-Fault", "NO FAULT"],
        "Cigna": ["Cigna", "CIGNA", "Cigna Health", "Cigna PPO"],
        "Anthem": ["Anthem", "ANTHEM", "Anthem BCBS", "Anthem Blue Cross"],
    }

    return random.choice(mapping.get(payer_name, [payer_name]))


def clean_round(value):
    value = round(value, 2)

    cents = int(round((value - int(value)) * 100))
    if cents in [0, 10, 20, 25, 50, 75]:
        value += random.choice([0.13, 0.27, 0.41, 0.63, 0.89])

    return round(value, 2)


def claim_charge(base_allowed):
    return clean_round(base_allowed * random.uniform(1.85, 3.72))


def allowed_amount(charge):
    return clean_round(charge * random.uniform(0.39, 0.74))


def insurance_payment_amount(allowed, status):
    if status == "Paid":
        pct = random.uniform(0.76, 0.99)
    elif status == "Partially Paid":
        pct = random.uniform(0.27, 0.69)
    else:
        pct = random.uniform(0.00, 0.18)

    return clean_round(allowed * pct)


def aging_bucket(days):
    if days <= 30:
        return "0-30"
    elif days <= 60:
        return "31-60"
    elif days <= 90:
        return "61-90"
    elif days <= 120:
        return "91-120"
    return "120+"


# ============================================================
# MASTER / REFERENCE DATA
# ============================================================

clinics = [
    {"clinic_id": "CLN001", "clinic_name": "Downtown Medical Center", "city": "New York"},
    {"clinic_id": "CLN002", "clinic_name": "Westside Specialty Clinic", "city": "Brooklyn"},
    {"clinic_id": "CLN003", "clinic_name": "North Medical Group", "city": "Queens"},
    {"clinic_id": "CLN004", "clinic_name": "Long Island Spine Center", "city": "Ronkonkoma"},
    {"clinic_id": "CLN005", "clinic_name": "Metro Pain Institute", "city": "Bronx"},
    {"clinic_id": "CLN006", "clinic_name": "Hudson Specialty Care", "city": "White Plains"},
]

specialties = [
    "Pain Management",
    "Orthopedics",
    "Spine Surgery",
    "Neurology",
    "Physical Medicine",
    "Sports Medicine",
]

providers = []

for i in range(1, N_PROVIDER_COUNT + 1):
    providers.append({
        "provider_id": f"PRV{i:03d}",
        "provider_name": fake.name(),
        "specialty": random.choice(specialties),
        "clinic_id": random.choice(clinics)["clinic_id"],
        "npi": fake.numerify("##########") if random.random() > 0.04 else None,
        "active_flag": random.choice([True, True, True, False]),
    })

payers = [
    {"payer_id": "PAY001", "payer_name": "Aetna", "payer_type": "Commercial"},
    {"payer_id": "PAY002", "payer_name": "UnitedHealthcare", "payer_type": "Commercial"},
    {"payer_id": "PAY003", "payer_name": "Blue Cross Blue Shield", "payer_type": "Commercial"},
    {"payer_id": "PAY004", "payer_name": "Medicare", "payer_type": "Government"},
    {"payer_id": "PAY005", "payer_name": "Medicaid", "payer_type": "Government"},
    {"payer_id": "PAY006", "payer_name": "Workers Comp", "payer_type": "Workers Comp"},
    {"payer_id": "PAY007", "payer_name": "No Fault", "payer_type": "No Fault"},
    {"payer_id": "PAY008", "payer_name": "Cigna", "payer_type": "Commercial"},
    {"payer_id": "PAY009", "payer_name": "Anthem", "payer_type": "Commercial"},
]

collectors = []

for i in range(1, N_COLLECTOR_COUNT + 1):
    collectors.append({
        "collector_id": f"COL{i:03d}",
        "collector_name": fake.name(),
        "team": random.choice(["AR Follow-Up", "IDR", "Denials", "Payment Posting"]),
        "manager": random.choice(["Manager A", "Manager B", "Manager C"]),
    })

cpt_codes = [
    {"cpt_code": "99203", "service_line": "New Patient Visit", "avg_allowed": 183.47},
    {"cpt_code": "99213", "service_line": "Established Visit", "avg_allowed": 126.83},
    {"cpt_code": "97110", "service_line": "Therapeutic Exercise", "avg_allowed": 94.71},
    {"cpt_code": "64483", "service_line": "Injection", "avg_allowed": 972.38},
    {"cpt_code": "62323", "service_line": "Epidural Injection", "avg_allowed": 1218.64},
    {"cpt_code": "29881", "service_line": "Surgery", "avg_allowed": 4873.29},
    {"cpt_code": "63047", "service_line": "Spine Surgery", "avg_allowed": 6384.52},
    {"cpt_code": "20610", "service_line": "Joint Injection", "avg_allowed": 284.63},
]

pd.DataFrame(providers).to_json(BASE / "drchrono" / "Provider_Master_Extract.json", orient="records", indent=2)
pd.DataFrame(clinics).to_json(BASE / "drchrono" / "Clinic_Master_Extract.json", orient="records", indent=2)
pd.DataFrame(payers).to_json(BASE / "billing_platform" / "Payer_Master_Reference.json", orient="records", indent=2)
pd.DataFrame(collectors).to_csv(BASE / "collector_workqueue" / "Collector_Master.csv", index=False)
pd.DataFrame(cpt_codes).to_csv(BASE / "reference" / "CPT_Master.csv", index=False)


# ============================================================
# PATIENT MASTER EXTRACT
# ============================================================

patients = []

for i in range(1, N_PATIENTS + 1):
    patients.append({
        "patient_id": f"PAT{i:07d}",
        "first_name": messy_text(fake.first_name()),
        "last_name": messy_text(fake.last_name()),
        "dob": fake.date_of_birth(minimum_age=18, maximum_age=91).strftime(
            random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])
        ),
        "gender": random.choice(["Male", "Female", "Other"]),
        "phone": messy_phone(),
        "email": fake.email() if random.random() > 0.11 else None,
        "state": random.choice(["NY", "NJ", "CT", "PA"]),
        "zip_code": fake.zipcode(),
        "created_date": random_date().strftime(random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])),
    })

patients_df = pd.DataFrame(patients)

duplicates = patients_df.sample(N_DUPLICATE_PATIENTS).copy()
duplicates["patient_id"] = [f"PATDUP{i:07d}" for i in range(1, len(duplicates) + 1)]
duplicates["first_name"] = duplicates["first_name"].apply(lambda x: messy_text(str(x)))
duplicates["last_name"] = duplicates["last_name"].apply(lambda x: messy_text(str(x)))
patients_df = pd.concat([patients_df, duplicates], ignore_index=True)

patients_df.to_json(
    BASE / "drchrono" / f"Patient_Master_Extract_{EXTRACT_DATE}.json",
    orient="records",
    indent=2,
)


# ============================================================
# APPOINTMENT SCHEDULE EXTRACT
# ============================================================

appointments = []

for i in range(1, N_APPOINTMENTS + 1):
    patient = patients_df.sample(1).iloc[0]
    provider = random.choice(providers)
    appt_date = random_date()
    scheduled_date = appt_date - pd.Timedelta(days=random.randint(1, 49))

    clinic_id = provider["clinic_id"]

    if clinic_id == "CLN004":
        weights = [0.67, 0.09, 0.17, 0.07]
    else:
        weights = [0.78, 0.08, 0.06, 0.08]

    status = random.choices(
        ["Completed", "Cancelled", "No Show", "Scheduled"],
        weights=weights,
        k=1,
    )[0]

    appointments.append({
        "appointment_id": f"APT{i:08d}",
        "patient_id": patient["patient_id"],
        "provider_id": provider["provider_id"] if random.random() > 0.012 else None,
        "clinic_id": clinic_id,
        "appointment_date": appt_date.strftime(random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])),
        "scheduled_date": scheduled_date.strftime(random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])),
        "appointment_status": status,
        "visit_type": random.choice(["New Patient", "Follow Up", "Procedure", "Post Op", "Telehealth"]),
        "lead_source": random.choice(["Google Ads", "Meta Ads", "Referral", "Organic", "Direct", "Attorney Referral"]),
    })

appointments_df = pd.DataFrame(appointments)

appointments_df.to_json(
    BASE / "drchrono" / f"Appointment_Schedule_Extract_{EXTRACT_DATE}.json",
    orient="records",
    indent=2,
)


# ============================================================
# CLAIMS EXPORT
# ============================================================

claims = []
completed_appts = appointments_df[appointments_df["appointment_status"] == "Completed"].copy()

for _, appt in completed_appts.iterrows():
    if random.random() < 0.035:
        continue

    cpt = random.choice(cpt_codes)
    payer = random.choice(payers)
    collector = random.choice(collectors)

    dos = pd.to_datetime(appt["appointment_date"], errors="coerce")
    if pd.isna(dos):
        continue

    submission_date = dos + pd.Timedelta(days=random.randint(1, 23))

    charge = claim_charge(cpt["avg_allowed"])
    allowed = allowed_amount(charge)

    if payer["payer_id"] in ["PAY006", "PAY007"]:
        status_weights = [0.49, 0.22, 0.16, 0.13]
    elif payer["payer_id"] in ["PAY003", "PAY004"]:
        status_weights = [0.72, 0.09, 0.10, 0.09]
    else:
        status_weights = [0.63, 0.15, 0.12, 0.10]

    status = random.choices(
        ["Paid", "Denied", "Pending", "Partially Paid"],
        weights=status_weights,
        k=1,
    )[0]

    denial_reason = None
    if status == "Denied":
        denial_reason = random.choice([
            "Missing Authorization",
            "Incorrect CPT",
            "Eligibility Issue",
            "Medical Necessity",
            "Timely Filing",
            "Coordination of Benefits",
            "Documentation Requested",
        ])

    claims.append({
        "claim_id": f"CLM{len(claims)+1:08d}",
        "appointment_id": appt["appointment_id"],
        "patient_id": appt["patient_id"],
        "provider_id": appt["provider_id"],
        "clinic_id": appt["clinic_id"],
        "payer_id": payer["payer_id"],
        "payer_name_raw": messy_payer_name(payer["payer_name"]),
        "collector_id": collector["collector_id"],
        "cpt_code": cpt["cpt_code"],
        "dos": dos.strftime(random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])),
        "submission_date": submission_date.strftime(random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])),
        "charge_amount": charge,
        "allowed_amount": allowed,
        "claim_status": status,
        "denial_reason": denial_reason,
        "auth_required_flag": random.choice([True, False, False]),
        "auth_on_file_flag": random.choice([True, True, False]),
    })

claims_df = pd.DataFrame(claims)

claims_df = pd.concat([claims_df, claims_df.sample(113)], ignore_index=True)

claims_df.to_json(
    BASE / "billing_platform" / f"Claims_Export_{EXTRACT_DATE}.json",
    orient="records",
    indent=2,
)


# ============================================================
# PAYMENT POSTING EXPORT
# ============================================================

payments = []
unique_claims = claims_df.drop_duplicates("claim_id").copy()

for _, claim in unique_claims.iterrows():
    if claim["claim_status"] not in ["Paid", "Partially Paid"]:
        continue

    submission_date = pd.to_datetime(claim["submission_date"], errors="coerce")
    if pd.isna(submission_date):
        continue

    slow_payer = claim["payer_id"] in ["PAY006", "PAY007"]
    days_to_pay = random.randint(44, 97) if slow_payer else random.randint(8, 43)

    payment_date = submission_date + pd.Timedelta(days=days_to_pay)

    total_insurance_payment = insurance_payment_amount(claim["allowed_amount"], claim["claim_status"])
    patient_payment = realistic_money(8.37, 246.91) if random.random() > 0.71 else 0
    adjustment = clean_round(claim["charge_amount"] - claim["allowed_amount"])
    writeoff = clean_round(max(claim["allowed_amount"] - total_insurance_payment - patient_payment, 0))

    split_count = random.choices([1, 2, 3], weights=[0.83, 0.13, 0.04], k=1)[0]

    remaining = total_insurance_payment

    for split in range(1, split_count + 1):
        if split == split_count:
            split_amt = remaining
        else:
            split_amt = clean_round(total_insurance_payment * random.uniform(0.25, 0.58))
            remaining = clean_round(remaining - split_amt)

        payments.append({
            "payment_id": f"PMT{len(payments)+1:08d}",
            "claim_id": claim["claim_id"],
            "patient_id": claim["patient_id"],
            "payer_id": claim["payer_id"],
            "payment_date": (payment_date + pd.Timedelta(days=random.randint(0, 9))).strftime(
                random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])
            ),
            "deposit_date": (payment_date + pd.Timedelta(days=random.randint(0, 4))).strftime("%Y-%m-%d"),
            "insurance_payment": split_amt,
            "patient_payment": patient_payment if split == 1 else 0,
            "adjustment_amount": adjustment if split == 1 else 0,
            "writeoff_amount": writeoff if split == split_count else 0,
            "payment_method": random.choice(["ERA", "EFT", "Check", "Credit Card"]),
            "posting_status": "Posted",
        })

    if random.random() < 0.018:
        payments.append({
            "payment_id": f"PMTREV{len(payments)+1:08d}",
            "claim_id": claim["claim_id"],
            "patient_id": claim["patient_id"],
            "payer_id": claim["payer_id"],
            "payment_date": (payment_date + pd.Timedelta(days=random.randint(10, 38))).strftime("%Y-%m-%d"),
            "deposit_date": (payment_date + pd.Timedelta(days=random.randint(10, 38))).strftime("%Y-%m-%d"),
            "insurance_payment": clean_round(-abs(total_insurance_payment * random.uniform(0.18, 0.54))),
            "patient_payment": 0,
            "adjustment_amount": 0,
            "writeoff_amount": 0,
            "payment_method": "ERA",
            "posting_status": "Reversal",
        })

payments_df = pd.DataFrame(payments)

for i in range(1, 37):
    payments_df.loc[len(payments_df)] = {
        "payment_id": f"PMTORPHAN{i:07d}",
        "claim_id": f"MISSING{i:07d}",
        "patient_id": random.choice(patients_df["patient_id"].tolist()),
        "payer_id": random.choice([p["payer_id"] for p in payers]),
        "payment_date": random_date().strftime("%Y-%m-%d"),
        "deposit_date": random_date().strftime("%Y-%m-%d"),
        "insurance_payment": realistic_money(183.41, 2487.93),
        "patient_payment": 0,
        "adjustment_amount": 0,
        "writeoff_amount": 0,
        "payment_method": "ERA",
        "posting_status": "Unmatched",
    }

payments_df.to_json(
    BASE / "billing_platform" / f"Payment_Posting_Export_{EXTRACT_DATE}.json",
    orient="records",
    indent=2,
)


# ============================================================
# DENIALS EXPORT
# ============================================================

denials_df = claims_df[claims_df["claim_status"] == "Denied"].drop_duplicates("claim_id").copy()
denials_df["denial_id"] = [f"DEN{i:08d}" for i in range(1, len(denials_df) + 1)]
denials_df["appeal_status"] = np.random.choice(
    ["Appealed", "Not Appealed", "Won", "Lost", "Pending Review"],
    size=len(denials_df),
    p=[0.27, 0.31, 0.17, 0.13, 0.12],
)
denials_df["denied_amount"] = denials_df["allowed_amount"].apply(
    lambda x: clean_round(x * random.uniform(0.88, 1.04))
)

denials_df[
    [
        "denial_id",
        "claim_id",
        "patient_id",
        "payer_id",
        "denial_reason",
        "appeal_status",
        "denied_amount",
    ]
].to_json(
    BASE / "billing_platform" / f"Denials_Export_{EXTRACT_DATE}.json",
    orient="records",
    indent=2,
)


# ============================================================
# IDR TRACKING REPORT
# ============================================================

eligible_claims = claims_df[
    (claims_df["claim_status"].isin(["Denied", "Partially Paid"])) |
    (claims_df["payer_id"].isin(["PAY006", "PAY007"]))
].drop_duplicates("claim_id")

idr_sample_n = min(N_IDR_SAMPLE, len(eligible_claims))
idr_base = eligible_claims.sample(idr_sample_n)

idr_rows = []

for _, claim in idr_base.iterrows():
    if claim["payer_id"] == "PAY007":
        weights = [0.42, 0.18, 0.17, 0.16, 0.07]
    elif claim["payer_id"] == "PAY006":
        weights = [0.29, 0.27, 0.19, 0.17, 0.08]
    else:
        weights = [0.31, 0.22, 0.18, 0.20, 0.09]

    idr_status = random.choices(
        ["IDR Won", "IDR Lost", "Negotiation", "Pending", "No IDR"],
        weights=weights,
        k=1,
    )[0]

    submission_date = pd.to_datetime(claim["submission_date"], errors="coerce")
    if pd.isna(submission_date):
        continue

    date_submitted = submission_date + pd.Timedelta(days=random.randint(19, 79))
    determination_date = None

    if idr_status not in ["Negotiation", "Pending", "No IDR"]:
        determination_date = date_submitted + pd.Timedelta(days=random.randint(16, 94))

    additional_owed = clean_round(claim["allowed_amount"] * random.uniform(0.31, 1.31))

    if idr_status == "IDR Won":
        additional_collected = clean_round(additional_owed * random.uniform(0.58, 0.97))
    elif idr_status == "IDR Lost":
        additional_collected = clean_round(additional_owed * random.uniform(0.00, 0.19))
    elif idr_status == "Negotiation":
        additional_collected = clean_round(additional_owed * random.uniform(0.00, 0.31))
    else:
        additional_collected = 0

    idr_rows.append({
        "idr_id": f"IDR{len(idr_rows)+1:08d}",
        "claim_id": claim["claim_id"],
        "patient_id": claim["patient_id"],
        "provider_id": claim["provider_id"],
        "payer_id": claim["payer_id"],
        "collector_id": claim["collector_id"],
        "cpt_code": claim["cpt_code"],
        "idr_status": idr_status,
        "date_submitted": date_submitted.strftime("%Y-%m-%d"),
        "determination_date": determination_date.strftime("%Y-%m-%d") if determination_date else None,
        "additional_owed": additional_owed,
        "additional_collected": additional_collected,
        "outstanding_balance": clean_round(additional_owed - additional_collected),
        "insurance_offer_amount": clean_round(claim["allowed_amount"] * random.uniform(0.21, 0.64)),
        "idr_offer_amount": clean_round(claim["allowed_amount"] * random.uniform(0.71, 1.43)),
        "idr_type": random.choice(["Federal", "State"]),
    })

idr_df = pd.DataFrame(idr_rows)

idr_df.to_excel(
    BASE / "idr_tracking" / f"IDR_Tracking_Report_{EXTRACT_DATE}.xlsx",
    index=False,
)

idr_df[idr_df["idr_type"] == "Federal"].to_csv(
    BASE / "idr_tracking" / "Federal_IDR_Tracker.csv",
    index=False,
)

idr_df[idr_df["idr_type"] == "State"].to_csv(
    BASE / "idr_tracking" / "State_IDR_Tracker.csv",
    index=False,
)


# ============================================================
# COLLECTOR WORKQUEUE + AGING SNAPSHOT
# ============================================================

collector_rows = []
aging_rows = []
snapshot_date = pd.Timestamp(EXTRACT_DATE)

workqueue_sample = unique_claims.sample(min(N_COLLECTOR_SAMPLE, len(unique_claims)))

for _, claim in workqueue_sample.iterrows():
    dos = pd.to_datetime(claim["dos"], errors="coerce")
    if pd.isna(dos):
        continue

    days_outstanding = max((snapshot_date - dos).days, 0)
    bucket = aging_bucket(days_outstanding)

    if bucket == "120+":
        current_balance = realistic_money(417.29, 6928.84)
    elif bucket == "91-120":
        current_balance = realistic_money(238.44, 4217.93)
    else:
        current_balance = realistic_money(31.28, 2814.77)

    last_followup = snapshot_date - pd.Timedelta(days=random.randint(0, 67))

    collector_rows.append({
        "activity_id": f"ACT{len(collector_rows)+1:08d}",
        "claim_id": claim["claim_id"],
        "collector_id": claim["collector_id"],
        "activity_date": last_followup.strftime("%Y-%m-%d"),
        "activity_type": random.choice([
            "Call",
            "Note",
            "Appeal Submitted",
            "Payer Follow-up",
            "Payment Follow-up",
            "Eligibility Check",
            "Authorization Review",
        ]),
        "touches": random.randint(0, 9),
        "collector_status": random.choice([
            "Worked",
            "Pending",
            "Escalated",
            "Closed",
            "Needs Follow-up",
            "Waiting on Payer",
        ]),
        "notes": random.choice([
            "Called payer for status update",
            "Pending EOB",
            "Appeal submitted",
            "Waiting for additional documentation",
            "Claim under review",
            "Payment expected next cycle",
            "Authorization requested",
            "Eligibility verified",
        ]),
    })

    aging_rows.append({
        "snapshot_date": snapshot_date.strftime("%Y-%m-%d"),
        "claim_id": claim["claim_id"],
        "collector_id": claim["collector_id"],
        "payer_id": claim["payer_id"],
        "provider_id": claim["provider_id"],
        "clinic_id": claim["clinic_id"],
        "days_outstanding": days_outstanding,
        "aging_bucket": bucket,
        "current_balance": current_balance,
    })

collector_df = pd.DataFrame(collector_rows)
aging_df = pd.DataFrame(aging_rows)

collector_df.to_csv(
    BASE / "collector_workqueue" / f"Collector_Workqueue_{EXTRACT_DATE}.csv",
    index=False,
)

aging_df.to_csv(
    BASE / "collector_workqueue" / f"Claim_Aging_Snapshot_{EXTRACT_DATE}.csv",
    index=False,
)


# ============================================================
# MARKETING EXPORTS
# ============================================================

dates = pd.date_range(START_DATE, END_DATE, freq="D")

campaigns = [
    ("Google Ads", "Pain Management Search"),
    ("Google Ads", "Spine Specialist Near Me"),
    ("Google Ads", "Orthopedic Surgeon Search"),
    ("Meta Ads", "Back Pain Awareness"),
    ("Meta Ads", "Joint Pain Campaign"),
    ("Bing Ads", "Workers Comp Injury Search"),
    ("Bing Ads", "No Fault Pain Doctor"),
]

marketing = []

for date in dates:
    for platform, campaign in campaigns:
        if random.random() < 0.07:
            continue

        spend = realistic_money(87.43, 973.82)

        if platform == "Google Ads":
            ctr = random.uniform(0.025, 0.072)
            lead_rate = random.uniform(0.07, 0.19)
        elif platform == "Meta Ads":
            ctr = random.uniform(0.009, 0.041)
            lead_rate = random.uniform(0.04, 0.14)
        else:
            ctr = random.uniform(0.012, 0.052)
            lead_rate = random.uniform(0.03, 0.12)

        impressions = realistic_count(2198, 76432)
        clicks = max(1, int(impressions * ctr))
        leads = max(0, int(clicks * lead_rate))

        marketing.append({
            "date": date.strftime("%Y-%m-%d"),
            "platform": platform,
            "campaign_name": campaign if random.random() > 0.018 else None,
            "spend": spend,
            "impressions": impressions,
            "clicks": clicks,
            "leads": leads,
        })

marketing_df = pd.DataFrame(marketing)

marketing_df[marketing_df["platform"] == "Google Ads"].to_csv(
    BASE / "google_ads" / "Campaign_Performance_2025_2026.csv",
    index=False,
)

marketing_df[marketing_df["platform"] == "Meta Ads"].to_csv(
    BASE / "meta_ads" / "Campaign_Insights_2025_2026.csv",
    index=False,
)

marketing_df[marketing_df["platform"] == "Bing Ads"].to_csv(
    BASE / "bing_ads" / "Campaign_Performance_2025_2026.csv",
    index=False,
)


# ============================================================
# CALL CENTER EXPORT
# ============================================================

calls = []

for i in range(1, N_CALLS + 1):
    patient = patients_df.sample(1).iloc[0]
    answered = random.random() > 0.183
    booked = answered and random.random() > 0.487

    calls.append({
        "call_id": f"CALL{i:08d}",
        "patient_id": patient["patient_id"] if random.random() > 0.097 else None,
        "caller_phone": patient["phone"],
        "call_date": random_date().strftime(random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])),
        "duration_seconds": random.randint(18, 1473) if answered else 0,
        "answered_flag": answered,
        "missed_flag": not answered,
        "booked_appointment_flag": booked,
        "agent_name": random.choice(["Agent A", "Agent B", "Agent C", "Agent D", "Agent E"]),
        "lead_source": random.choice(["Google Ads", "Meta Ads", "Referral", "Organic", "Direct", "Attorney Referral"]),
    })

calls_df = pd.DataFrame(calls)

calls_df.to_csv(
    BASE / "call_center" / "Inbound_Call_Log.csv",
    index=False,
)


# ============================================================
# CRM LEAD PIPELINE EXPORT
# ============================================================

referrals = []

for i in range(1, N_LEADS + 1):
    patient = patients_df.sample(1).iloc[0]

    referrals.append({
        "lead_id": f"LEAD{i:08d}",
        "patient_id": patient["patient_id"],
        "created_date": random_date().strftime("%Y-%m-%d"),
        "source": random.choice([
            "Physician Referral",
            "Attorney Referral",
            "Google Ads",
            "Meta Ads",
            "Insurance Directory",
            "Walk-in",
            "Organic",
        ]),
        "referral_partner": random.choice(["Partner A", "Partner B", "Partner C", "Partner D", "None"]),
        "pipeline_stage": random.choice(["New Lead", "Contacted", "Scheduled", "Completed", "Lost"]),
        "lost_reason": random.choice([
            None,
            None,
            None,
            "No Response",
            "Insurance Not Accepted",
            "Chose Competitor",
            "Appointment Too Far",
        ]),
    })

crm_df = pd.DataFrame(referrals)

crm_df.to_csv(
    BASE / "crm" / "Lead_Pipeline_Export.csv",
    index=False,
)


# ============================================================
# FINANCE EXPORTS
# ============================================================

months = pd.date_range(START_DATE, END_DATE, freq="MS")
finance = []

for month in months:
    for clinic in clinics:
        finance.append({
            "month": month.strftime("%Y-%m"),
            "clinic_id": clinic["clinic_id"],
            "rent_cost": realistic_money(18374.21, 45792.84),
            "admin_cost": realistic_money(25193.47, 70418.63),
            "supplies_cost": realistic_money(8127.29, 24982.78),
            "software_cost": realistic_money(3184.92, 8931.57),
            "marketing_budget": realistic_money(20387.35, 85492.61),
        })

finance_df = pd.DataFrame(finance)

finance_df.to_excel(
    BASE / "finance" / "Monthly_Operating_Expenses.xlsx",
    index=False,
)

salary = []

for provider in providers:
    salary.append({
        "provider_id": provider["provider_id"],
        "provider_name": provider["provider_name"],
        "monthly_salary_cost": realistic_money(18273.41, 42896.73),
    })

salary_df = pd.DataFrame(salary)

salary_df.to_excel(
    BASE / "finance" / "Provider_Compensation.xlsx",
    index=False,
)


# ============================================================
# SUMMARY
# ============================================================

print("Source System Initializer completed successfully.")
print("De-identified source-system-style extracts saved under data/source_systems/")
print(f"Patients: {len(patients_df):,}")
print(f"Appointments: {len(appointments_df):,}")
print(f"Claims: {len(claims_df):,}")
print(f"Payments: {len(payments_df):,}")
print(f"Denials: {len(denials_df):,}")
print(f"IDR Records: {len(idr_df):,}")
print(f"Collector Workqueue Records: {len(collector_df):,}")
print(f"Aging Snapshot Records: {len(aging_df):,}")
print(f"Marketing Records: {len(marketing_df):,}")
print(f"Inbound Call Records: {len(calls_df):,}")
print(f"CRM Lead Records: {len(crm_df):,}")
print(f"Finance Expense Records: {len(finance_df):,}")
print(f"Provider Compensation Records: {len(salary_df):,}")