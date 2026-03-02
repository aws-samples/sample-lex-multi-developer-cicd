from .evaluate_lex_conditional_expression import evaluate_lex_conditional_expression


def test_lex_conditional_expression_evaluation_true():
    conditional_expression = '({Four_or_Younger}="no") OR ({Change_Pickup_Dropoff_Details_Prompt}="no") OR ({Domestic_or_International_Travel_Prompt}="yes") OR ({Domestic_or_International_Travel_Prompt}="no") OR ({Age_5_to_14}="something_else") OR ({Book_for_Unaccompanied_Minor_Prompt}="no") OR ({View_Documents_Prompt}="yes") OR ({View_Documents_Prompt}="no") OR ({Additional_Help_Prompt}="no")'
    slot_values = {
        "Four_or_Younger": {"value": {"interpretedValue": "yes"}},
        "Change_Pickup_Dropoff_Details_Prompt": {"value": {"interpretedValue": "no"}},
        "Domestic_or_International_Travel_Prompt": {
            "value": {"interpretedValue": "no"}
        },
        "Age_5_to_14": {"value": {"interpretedValue": "something_else"}},
        "Book_for_Unaccompanied_Minor_Prompt": {"value": {"interpretedValue": "yes"}},
        "View_Documents_Prompt": {"value": {"interpretedValue": "yes"}},
        "Additional_Help_Prompt": {"value": {"interpretedValue": "yes"}},
    }

    assert (
        evaluate_lex_conditional_expression(conditional_expression, slot_values) == True
    )


def test_lex_conditional_expression_evaluation_false():
    conditional_expression = '({Four_or_Younger}="no") OR ({Change_Pickup_Dropoff_Details_Prompt}="no") OR ({Domestic_or_International_Travel_Prompt}="yes") OR ({Domestic_or_International_Travel_Prompt}="no") OR ({Age_5_to_14}="something_else") OR ({Book_for_Unaccompanied_Minor_Prompt}="no") OR ({View_Documents_Prompt}="yes") OR ({View_Documents_Prompt}="no") OR ({Additional_Help_Prompt}="no")'
    slot_values = {
        "Four_or_Younger": {"value": {"interpretedValue": "yes"}},
    }

    assert (
        evaluate_lex_conditional_expression(conditional_expression, slot_values)
        == False
    )
