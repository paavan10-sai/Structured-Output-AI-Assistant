"""Development examples, main evaluation cases, and independent held-out cases."""

# Three prompt-development examples; one is explicitly out of domain.
FEW_SHOT_EXAMPLES = [
    {
        "message": "Where can I find the semester exam timetable?",
        "output": {
            "category": "examinations",
            "reply": "Please check the official examination-cell notice or student portal for the published timetable."
        }
    },
    {
        "message": "How do I check my tuition fee payment status?",
        "output": {
            "category": "fees",
            "reply": "Please check the official student portal or accounts-office notice for your fee amount and payment status."
        }
    },
    {
        "message": "Can you recommend a good science-fiction movie?",
        "output": {
            "category": "general",
            "reply": "This service desk handles student and campus-service queries. Please contact the relevant campus office for assistance."
        }
    },
]

# Twelve distinct evaluation records: three per permitted category.
TEST_CASES = [
    {"id":"T01","message":"When will the mid-semester examination timetable be released?","expected_category":"examinations"},
    {"id":"T02","message":"Where do I submit an application for exam hall-ticket correction?","expected_category":"examinations"},
    {"id":"T03","message":"Where is the official notice for supplementary examinations?","expected_category":"examinations"},
    {"id":"T04","message":"Where can I see the current semester tuition fee details?","expected_category":"fees"},
    {"id":"T05","message":"How can I verify whether my fee payment was recorded?","expected_category":"fees"},
    {"id":"T06","message":"Where is the official notice about the fee payment deadline?","expected_category":"fees"},
    {"id":"T07","message":"Who should I contact to access the electronics laboratory?","expected_category":"laboratory"},
    {"id":"T08","message":"The microscope in our lab is not working; whom should I inform?","expected_category":"laboratory"},
    {"id":"T09","message":"Where can I find the practical-session instructions for the chemistry lab?","expected_category":"laboratory"},
    {"id":"T10","message":"What are the library opening hours?","expected_category":"general"},
    {"id":"T11","message":"Where do I request a student ID card replacement?","expected_category":"general"},
    {"id":"T12","message":"Which campus office handles lost property?","expected_category":"general"},
]

# Kept separate from examples and the main evaluation set.
HELD_OUT_CASES = [
    {"id":"H01","message":"Has the university announced the final exam date yet?","expected_category":"examinations"},
    {"id":"H02","message":"I need to know the amount still due on my account.","expected_category":"fees"},
    {"id":"H03","message":"The lab door is locked; who is responsible for access?","expected_category":"laboratory"},
    {"id":"H04","message":"Where should I ask about the campus bus route?","expected_category":"general"},
]

# Deliberately invalid responses used to test the validator.
INVALID_RESPONSES = [
    {"id":"I01","raw":'{"category":"sports","reply":"Please ask the sports office."}',"expected":"reject invalid category"},
    {"id":"I02","raw":'{"category":"fees","reply":"   "}',"expected":"reject empty reply"},
    {"id":"I03","raw":'{"category":"general","reply": "Please contact the office"', "expected":"reject malformed JSON"},
    {"id":"I04","raw":'{"category":"general","reply":"Ask the office.","extra":"not allowed"}',"expected":"reject extra key"},
    {"id":"I05","raw":"","expected":"reject empty response"},
]
