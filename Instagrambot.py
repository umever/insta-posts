from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep
from random import randint
chromewebdriver =webdriver.Chrome(ChromeDriverManager().install())
chromewebdriver.get('https://instagram.com')
sleep(3)
username=chromewebdriver.find_element_by_name('username')
password=chromewebdriver.find_element_by_name('password')
username.send_keys('programmingkeda')
password.send_keys('#dummy#account1')
lbutton=chromewebdriver.find_element_by_css_selector('#loginForm > div > div:nth-child(3) > button')
lbutton.click()
sleep(randint(3,6))
notnow1=chromewebdriver.find_element_by_xpath('//*[@id="react-root"]/section/main/div/div/div/div/button')
notnow1.click()
notnow2=chromewebdriver.find_element_by_xpath('/html/body/div[4]/div/div/div/div[3]/button[2]')
notnow2.click()
chromewebdriver.get('https://www.instagram.com/explore/')
sleep(randint(3,8))
post=chromewebdriver.find_element_by_xpath('//*[@id="react-root"]/section/main/div/div[1]/div/div[1]/div[2]/div/a/div/div[2]')
post.click()
commentlist=['Awesome post','Amazing Post', 'Best post', 'Best thing on internet today']
for x in range(1,100):
    sleep(randint(2,7))
    if chromewebdriver.find_element_by_xpath('/html/body/div[5]/div[2]/div/article/header/div[2]/div[1]/div[2]/button').text =='Follow':
        chromewebdriver.find_element_by_xpath('/html/body/div[5]/div[2]/div/article/header/div[2]/div[1]/div[2]/button').click()
        like=chromewebdriver.find_element_by_xpath('/html/body/div[5]/div[2]/div/article/div[3]/section[1]/span[1]/button/div/span')
        like.click()
        sleep(randint(1,4))
        comment=chromewebdriver.find_element_by_xpath('/html/body/div[5]/div[2]/div/article/div[3]/section[1]/span[2]/button/div')
        comment.click()
        sleep(randint(1,2))
        commentbox=chromewebdriver.find_element_by_xpath('/html/body/div[5]/div[2]/div/article/div[3]/section[3]/div/form/textarea')
        commentbox.click()
        sleep(randint(2,5))
        commentbox.send_keys(commentlist[randint(0,3)])
        sleep(randint(2,6))
        post=chromewebdriver.find_element_by_xpath('/html/body/div[5]/div[2]/div/article/div[3]/section[3]/div/form/button')
        post.click()
        sleep(randint(3,5))
        chromewebdriver.find_element_by_link_text('Next').click()
    else:
        chromewebdriver.find_element_by_link_text('Next').click()

