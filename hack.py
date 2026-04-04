# This is some dummy text.
lorem = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam eu condimentum dolor, sed tincidunt nisi. Nunc in dui nec justo suscipit viverra. Aenean mollis finibus ante, posuere viverra leo convallis vitae. Orci varius natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus. Mauris luctus ornare ipsum, non sagittis ex. Suspendisse congue condimentum lacus, eget lacinia quam rutrum nec. Suspendisse tincidunt placerat lorem et dapibus. Sed vel faucibus lorem, non hendrerit sem. Vivamus euismod metus ac ex tempus congue. Duis eu elit et ex gravida posuere. Nulla facilisi."

# This is a cat.
cat = """
  @@                                   
 @@@@                                  
  @@@@                                 
   @@@                          @      
   @@@                        @@@@     
   @@@                       @@@@@@    
   @@@  @@@@@@@@@           @@@@@@@@@  
   @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ 
    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
   @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ 
   @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@     
   @@@@@@@@@@@@@@@@@@@@@@@@@@@@@       
   @@@@@@@@@@@@@@@@@@@@@@@@@@@@        
 @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@        
 @@@@@@@@@@@@@     @@@@@  @@@@@@       
@@@@@  @@@@@      @@@@@    @@@@@@      
@@@@    @@@@@     @@@@       @@@@@     
@@@@     @@@@@@@ @@@@@        @@@@@@@  
@@@@@      @@@@@  @@@@         @@@@@@  
   @                                   
"""

lorem_index = 0
for ch in cat:
    if ch == "@":
        ch = lorem[lorem_index]
        lorem_index += 1

    print(ch, end="")
