haaa trying the find like command in windws wiht python path lib module just basic as of now 
####### installltion #########
just add the wraper of file in sh as aliles 
1) in power shell type this 
notepad $PROFILE

2) add the line 
function find { python "C:\path\to\your\test.py" $args }

3) type this and reload the power shell will work 
 . $PROFILE

 ######## how to use it ###############
 find .  # list the prest working dir files 
 find /path/name # takes the file path naem 
 find /path/name --type f --name '*.sh'  # find the .sh files in given dir 
 find /path/naem --type d --name 'dirname'  # find the director name you need to find out 
 