from lib.postcode_checker import PostcodeChecker

def test_valid_postcodes_with_spaces():
    checker = PostcodeChecker()
    assert checker.check('M1 1AE') == True
    assert checker.check('E1W 9UA') == True
    assert checker.check('B12 0LT') == True
    assert checker.check('RG1 1AA') == True
    assert checker.check('EC2A 4HJ') == True
    assert checker.check('RG24 9SS') == True
    
    
def test_valid_postcodes_without_spaces():
    checker = PostcodeChecker()
    assert checker.check('M11AE') == True
    assert checker.check('E1W9UA') == True
    assert checker.check('B120LT') == True
    assert checker.check('RG11AA') == True
    assert checker.check('EC2A4HJ') == True
    assert checker.check('RG249SS') == True   
    
    
def test_invalid_postcodes():
    checker = PostcodeChecker()
    assert checker.check('91 1AE') == False
    assert checker.check('M1 1A44E') == False
