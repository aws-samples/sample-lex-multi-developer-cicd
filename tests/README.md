# Testing with the Lex emulator

Things to keep in mind: The Lex emulator reads data in from the lex-export in order to behave like Lex.  What that means is,
if you have updated the flow within the Lex UI, but have NOT exported it locally, the emulator will NOT have those changes.

- Please look at helpers.py for helpful tools.
- Please look at test_all_manually_written_test_cases.py for sample tests.
