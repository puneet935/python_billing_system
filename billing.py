#billing

def bill(samosa,tea,water,pav,s_rate,t_rate,w_rate,p_rate,gst):
    samosa1=samosa*s_rate
    tea1=tea*t_rate
    water1=water*w_rate
    pav1=pav*p_rate
    price=samosa1+tea1+water1+pav1
    gst_amt=price*gst/100
    final=price+gst_amt

    
    print("============ Billing ============")
    
    print("---------------------------------")
    print('Samosa price             :',samosa1)
    print('Tea price                :',tea1)
    print('Water price              :',water1)
    print('Pav price                :',pav1)
    print("---------------------------------")
    print('Total Price (Without GST):',price)
    print('GST Rate  "%"            :',gst)
    print("---------------------------------")
    print("GST Amout                :",gst_amt)
    print("---------------------------------")
    print('Final Price (With GST)   :',final)
    print("---------------------------------")
    print("---------------------------------")
#calling function
bill(int(input("Samosa Unit         :")),
    int(input("Tea    Unit         :")),
    int(input("Water  Unit         :")),
    int(input("Pav    Unit         :")),
    int(input("Samosa Rate         :")),
    int(input("Tea    Rate         :")),
    int(input("Water  Rate         :")),
    int(input("Pav    Rate         :")),
    int(input("GST    Rate         :"))),



    
