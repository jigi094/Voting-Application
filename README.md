# Voting-Application
**A  Voting Application
Which counts your vote every time you write your name . It will count your vote as first timer.
In end it will also clears the data.
**
[Installation Setup Steps.docx](https://github.com/user-attachments/files/30514383/Installation.Setup.Steps.docx)

**API Endpoints References**
**Before Update**
1 - URL - http://127.0.0.1:5000/vote/<name>
2 - Explanation - This endpoints record voters count every time name enters even if its is entering 1st time
3 - URL - http://127.0.0.1:5000/results
4 - Explanation - This endpoints returns the counts for all voters in JASON format.
**After Update**
1 - URL - http://127.0.0.1:5000/reset
2 - Explanation - This endpoints reset the data from the dictionary and also show no data. 

**GIT Workflow**
I have used the main branch for the voting application where user can see the counts of votes .
dev branch for the update in voting application where user can also clear the data. 
