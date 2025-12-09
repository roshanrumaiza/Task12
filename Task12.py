#below are the  Relative xpaths to locate the respective elements

#Element:Courses


Parent ://a[text()='Courses']/parent::div

First child://div[contains(@class,'⭐️rwl3jt-0 ')]/child::a

Ancestor:(//a[text()='Courses'])[2]/ancestor::*

All Following sibling:(//a[text()='Courses'])[2]//following-sibling::*


#Element:LIVE Classes

Parent://p[@id='liveclasseslink']/parent::div

First child://div[@id='liveclasses']/child::p

Second sibling:(//p[@id='liveclasseslink']/following-sibling::*)[1]

All Ancestor://p[@id='liveclasseslink']/ancestor::*

All following sibling://p[@id='liveclasseslink']/following-sibling::*


#Element:Practice

Parent://p[@id='practiceslink']/parent::div

First child://div[@id='practices']/child::p

Second sibling:(//p[@id='practiceslink']/following-sibling::*)[1]

All Ancestor://p[@id='practiceslink']/ancestor::*

All following sibling://p[@id='practiceslink']/following-sibling::*

#Element:Resources

Parent://p[@id='resourceslink']/parent::div

First child://div[@id='resources']/child::p

Second sibling:(//p[@id='resourceslink']/following-sibling::*)[1]

All Ancestor://p[@id='resourceslink']/ancestor::*

All following sibling://p[@id='resourceslink']/following-sibling::*


#Element:Products

Parent://p[@id='solutionslink']/parent::div

First child://div[@id='solutions']/child::p

Second sibling:(//p[@id='solutionslink']/following-sibling::*)[1]

All Ancestor://p[@id='solutionslink']/ancestor::*

All following sibling://p[@id='solutionslink']/following-sibling::*


#Element:Login

Parent://a[@id='login-btn']/parent::div

First child://div[contains(@class,'⭐️rawbli-0 items-center')]/child::a

All Ancestor:(//a[text()='Login'])[2]/ancestor::*

#Element:Sign up

Parent://a[text()='Sign up']/parent::div

First child://div[@class='⭐️rawbli-0']/child::a

All Ancestor://a[text()='Sign up']/ancestor::*


#Parent element of an element with the attribute "href':

1-(//a[@href='/courses/'])[1]/parent::div

2-(//a[@href="/sign-in/"])[2]/parent::div

3-(//a[@href="/register/"])[2]/parent::div




