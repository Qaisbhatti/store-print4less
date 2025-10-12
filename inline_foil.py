import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
# from urllib.parse import urlencode


chrome_options = Options()
# chrome_options.add_argument("--headless")

driver = webdriver.Chrome(options=chrome_options)

url = "https://store.print4less.com/store/product-view.html/29-Inline-Foil"

driver.get(url)
time.sleep(5)

with open("inline_foil.json", 'r', encoding='utf-8') as f:
    all_dropdown_data = json.loads(f.read())
main_data_list = []


type_ext = ""
size_ext = ""
quantity_ext = ""
paper_type_ext = ""
coating_type_ext = ""
colors_ext = ""
shape_ext = ""
radius_of_corners_ext = ""
drill_hole_ext = ""
pockets_ext = ""
product_orientation_ext = ""
blank_envelopes_ext = ""
spot_uv_sides_ext = ""
scoring_options_ext = ""
mailing_service_ext = ""
business_card_slit_ext = ""
cd_slit_ext = ""
print_turnaround_ext = ""


type_list = all_dropdown_data[0]["Type"]
type_disabled_count = 0
for type in range(0, len(type_list) + 1):
    if type_disabled_count == len(type_list):
        pass
    else:
        try:
            type_select = driver.find_element(By.XPATH, "//select[@optionname='Product Category']")
            type_element = type_select.find_element(By.XPATH, f".//option[text()='{type_list[type]}']")
            type_is_disabled = type_element.get_attribute("disabled")
            type_style_display = type_element.get_attribute("style")

            if type_is_disabled is None and ("display: none" not in type_style_display):
                type_ext = type_list[type]
                type_dropdown = driver.find_element(By.NAME, "Product Category")
                type_select = Select(type_dropdown)
                type_select.select_by_visible_text(f"{type_list[type]}")
            else:
                type_disabled_count += 1
                continue
        except:
            continue

    size_list = all_dropdown_data[1]["Size"]
    size_disabled_count = 0
    for size in range(0, len(size_list) + 1):
        if size_disabled_count == len(size_list):
            pass
        else:
            try:
                size_select = driver.find_element(By.XPATH, "//select[@optionname='Size']")
                size_element = size_select.find_element(By.XPATH, f".//option[text()='{size_list[size]}']")
                size_is_disabled = size_element.get_attribute("disabled")
                size_style_display = size_element.get_attribute("style")

                if size_is_disabled is None and ("display: none" not in size_style_display):
                    size_ext = size_list[size]
                    size_dropdown = driver.find_element(By.NAME, "Size")
                    size_select = Select(size_dropdown)
                    size_select.select_by_visible_text(f"{size_list[size]}")
                else:
                    size_disabled_count += 1
                    continue
            except:
                continue
            

        quantity_list = all_dropdown_data[2]["Quantity"]
        quantity_disabled_count = 0
        for quantity in range(0, len(quantity_list) + 1):
            if quantity_disabled_count == len(quantity_list):
                pass
            else:
                try:
                    quantity_select = driver.find_element(By.XPATH, "//select[@optionname='Quantity']")
                    quantity_element = quantity_select.find_element(By.XPATH, f".//option[text()='{quantity_list[quantity]}']")
                    quantity_is_disabled = quantity_element.get_attribute("disabled")
                    quantity_style_display = quantity_element.get_attribute("style")

                    if quantity_is_disabled is None and ("display: none" not in quantity_style_display):
                        quantity_ext = quantity_list[quantity]
                        quantity_dropdown = driver.find_element(By.NAME, "Quantity")
                        quantity_select = Select(quantity_dropdown)
                        quantity_select.select_by_visible_text(f"{quantity_list[quantity]}")
                    else:
                        quantity_disabled_count += 1
                        continue
                except:
                    continue

            paper_type_list = all_dropdown_data[3]["Paper Type"]
            paper_type_disabled_count = 0
            for paper_type in range(0, len(paper_type_list) + 1):
                if paper_type_disabled_count == len(paper_type_list):
                    pass
                else:
                    try:
                        paper_type_select = driver.find_element(By.XPATH, "//select[@optionname='Paper Type']")
                        paper_type_element = paper_type_select.find_element(By.XPATH, f".//option[text()='{paper_type_list[paper_type]}']")
                        paper_type_is_disabled = paper_type_element.get_attribute("disabled")
                        paper_type_style_display = paper_type_element.get_attribute("style")

                        if paper_type_is_disabled is None and ("display: none" not in paper_type_style_display):
                            paper_type_ext = paper_type_list[paper_type]
                            paper_type_dropdown = driver.find_element(By.NAME, "Paper Type")
                            paper_type_select = Select(paper_type_dropdown)
                            paper_type_select.select_by_visible_text(f"{paper_type_list[paper_type]}")
                        else:
                            paper_type_disabled_count += 1
                            continue
                    except:
                        continue  
                    

                coating_type_list = all_dropdown_data[4]['Coating Type']
                coating_type_disabled_count = 0
                for coating_type in range(0, len(coating_type_list) + 1):
                    if coating_type_disabled_count == len(coating_type_list):
                        pass
                    else:
                        try:
                            coating_type_select = driver.find_element(By.XPATH, "//select[@optionname='Coating Type']")
                            coating_type_element = coating_type_select.find_element(By.XPATH, f".//option[text()='{coating_type_list[coating_type]}']")
                            coating_type_is_disabled = coating_type_element.get_attribute("disabled")
                            coating_type_style_display = coating_type_element.get_attribute("style")

                            if coating_type_is_disabled is None and ("display: none" not in coating_type_style_display):
                                coating_type_ext = coating_type_list[coating_type]
                                coating_type_dropdown = driver.find_element(By.NAME, "Coating Type")
                                coating_type_select = Select(coating_type_dropdown)
                                coating_type_select.select_by_visible_text(f"{coating_type_list[coating_type]}")
                            else:
                                coating_type_disabled_count += 1
                                continue
                        except:
                            continue
                        
                            
                    colors_list = all_dropdown_data[5]['Colors']
                    colors_disabled_count = 0
                    for colors in range(0, len(colors_list) + 1):
                        if colors_disabled_count == len(colors_list):
                            pass
                        else:
                            try:
                                colors_select = driver.find_element(By.XPATH, "//select[@optionname='Colors']")
                                colors_element = colors_select.find_element(By.XPATH, f".//option[text()='{colors_list[colors]}']")
                                colors_is_disabled = colors_element.get_attribute("disabled")
                                colors_style_display = colors_element.get_attribute("style")

                                if colors_is_disabled is None and ("display: none" not in colors_style_display):
                                    colors_ext = colors_list[colors]
                                    colors_dropdown = driver.find_element(By.NAME, "Colors")
                                    colors_select = Select(colors_dropdown)
                                    colors_select.select_by_visible_text(f"{colors_list[colors]}")
                                else:
                                    colors_disabled_count += 1
                                    continue
                            except:
                                continue
                            

                        shape_list = all_dropdown_data[6]['Shape']
                        shape_disabled_count = 0
                        for shape in range(0, len(shape_list) + 1):
                            if shape_disabled_count == len(shape_list):
                                pass
                            else:
                                try:
                                    shape_select = driver.find_element(By.XPATH, "//select[@optionname='Shape']")
                                    shape_element = shape_select.find_element(By.XPATH, f".//option[text()='{shape_list[shape]}']")
                                    shape_is_disabled = shape_element.get_attribute("disabled")
                                    shape_style_display = shape_element.get_attribute("style")

                                    if shape_is_disabled is None and ("display: none" not in shape_style_display):
                                        shape_ext = shape_list[shape]
                                        shape_dropdown = driver.find_element(By.NAME, "Shape")
                                        shape_select = Select(shape_dropdown)
                                        shape_select.select_by_visible_text(f"{shape_list[shape]}")
                                    else:
                                        shape_disabled_count += 1
                                        continue
                                except:
                                    continue
                                

                            radius_of_corners_list = all_dropdown_data[7]["Radius of Corners"]
                            radius_of_corners_disabled_count = 0
                            for radius_of_corners in range(0, len(radius_of_corners_list) + 1):
                                if radius_of_corners_disabled_count == len(radius_of_corners_list):
                                    pass
                                else:
                                    try:
                                        radius_of_corners_select = driver.find_element(By.XPATH, "//select[@optionname='Radius of Corners']")
                                        radius_of_corners_element = radius_of_corners_select.find_element(By.XPATH, f".//option[text()='{radius_of_corners_list[radius_of_corners]}']")
                                        radius_of_corners_is_disabled = radius_of_corners_element.get_attribute("disabled")
                                        radius_of_corners_style_display = radius_of_corners_element.get_attribute("style")
                                        
                                        if radius_of_corners_is_disabled is None and ("display: none" not in radius_of_corners_style_display):
                                            radius_of_corners_ext = radius_of_corners_list[radius_of_corners]
                                            radius_of_corners_dropdown = driver.find_element(By.NAME, "Radius of Corners")
                                            radius_of_corners_select = Select(radius_of_corners_dropdown)
                                            radius_of_corners_select.select_by_visible_text(f"{radius_of_corners_list[radius_of_corners]}")
                                        else:
                                            radius_of_corners_disabled_count += 1 
                                            continue
                                    except:
                                        continue  

                                drill_hole_list = all_dropdown_data[8]["Drill Hole"]
                                drill_hole_disabled_count = 0
                                for drill_hole in range(0, len(drill_hole_list) + 1):
                                    if drill_hole_disabled_count == len(drill_hole_list):
                                        pass
                                    else:
                                        try:
                                            drill_hole_select = driver.find_element(By.XPATH, "//select[@optionname='Drill Hole']")
                                            drill_hole_element = drill_hole_select.find_element(By.XPATH, f".//option[text()='{drill_hole_list[drill_hole]}']")
                                            drill_hole_is_disabled = drill_hole_element.get_attribute("disabled")
                                            drill_hole_style_display = drill_hole_element.get_attribute("style")

                                            if drill_hole_is_disabled is None and ("display: none" not in drill_hole_style_display):
                                                drill_hole_ext = drill_hole_list[drill_hole]
                                                drill_hole_dropdown = driver.find_element(By.NAME, "Drill Hole")
                                                drill_hole_select = Select(drill_hole_dropdown)
                                                drill_hole_select.select_by_visible_text(f"{drill_hole_list[drill_hole]}")
                                            else:
                                                drill_hole_disabled_count += 1
                                                continue
                                        except:
                                            continue
                                        
                                    pockets_list = all_dropdown_data[9]["Pockets"]
                                    pockets_disabled_count = 0
                                    for pockets in range(0, len(pockets_list) + 1):
                                        if pockets_disabled_count == len(pockets_list):
                                            pass
                                        else:
                                            try:
                                                pockets_select = driver.find_element(By.XPATH, "//select[@optionname='Pockets']")
                                                pockets_element = pockets_select.find_element(By.XPATH, f".//option[text()='{pockets_list[pockets]}']")
                                                pockets_is_disabled = pockets_element.get_attribute("disabled")
                                                pockets_style_display = pockets_element.get_attribute("style")

                                                if pockets_is_disabled is None and ("display: none" not in pockets_style_display):
                                                    pockets_ext = pockets_list[pockets]
                                                    pockets_dropdown = driver.find_element(By.NAME, "Pockets")
                                                    pockets_select = Select(pockets_dropdown)
                                                    pockets_select.select_by_visible_text(f"{pockets_list[pockets]}")
                                                else:
                                                    pockets_disabled_count += 1
                                                    continue
                                            except:
                                                continue
                                                                       

                                        product_orientation_list = all_dropdown_data[10]['Product Orientation']
                                        product_orientation_disabled_count = 0
                                        for product_orientation in range(0, len(product_orientation_list) + 1):
                                            if product_orientation_disabled_count == len(product_orientation_list):
                                                pass
                                            else:
                                                try:
                                                    product_orientation_select = driver.find_element(By.XPATH, "//select[@optionname='Product Orientation']")
                                                    product_orientation_element = product_orientation_select.find_element(By.XPATH, f".//option[text()='{product_orientation_list[product_orientation]}']")
                                                    product_orientation_is_disabled = product_orientation_element.get_attribute("disabled")
                                                    product_orientation_style_display = product_orientation_element.get_attribute("style")
                                                    
                                                    if product_orientation_is_disabled is None and ("display: none" not in product_orientation_style_display):
                                                        product_orientation_ext = product_orientation_list[product_orientation]
                                                        product_orientation_dropdown = driver.find_element(By.NAME, "Product Orientation")
                                                        product_orientation_select = Select(product_orientation_dropdown)
                                                        product_orientation_select.select_by_visible_text(f"{product_orientation_list[product_orientation]}")
                                                    else:
                                                        product_orientation_disabled_count += 1
                                                        continue
                                                except:
                                                    continue
                                    

                                            blank_envelopes_list = all_dropdown_data[11]['Blank Envelopes']
                                            blank_envelopes_disabled_count = 0
                                            for blank_envelopes in range(0, len(blank_envelopes_list) + 1):
                                                if blank_envelopes_disabled_count == len(blank_envelopes_list):
                                                    pass
                                                else:
                                                    try:
                                                        blank_envelopes_select = driver.find_element(By.XPATH, "//select[@optionname='Blank Envelopes']")
                                                        blank_envelopes_element = blank_envelopes_select.find_element(By.XPATH, f".//option[text()='{blank_envelopes_list[blank_envelopes]}']")
                                                        blank_envelopes_is_disabled = blank_envelopes_element.get_attribute("disabled")
                                                        blank_envelopes_style_display = blank_envelopes_element.get_attribute("style")

                                                        if blank_envelopes_is_disabled is None and ("display: none" not in blank_envelopes_style_display):
                                                            blank_envelopes_ext = blank_envelopes_list[blank_envelopes]
                                                            blank_envelopes_dropdown = driver.find_element(By.NAME, "Blank Envelopes")
                                                            blank_envelopes_select = Select(blank_envelopes_dropdown)
                                                            blank_envelopes_select.select_by_visible_text(f"{blank_envelopes_list[blank_envelopes]}")
                                                        else:
                                                            blank_envelopes_disabled_count += 1
                                                            continue
                                                    except:
                                                        continue
                                        

                                                spot_uv_sides_list = all_dropdown_data[12]['Spot UV Sides']
                                                spot_uv_sides_disabled_count = 0
                                                for spot_uv_sides in range(0, len(spot_uv_sides_list) + 1):
                                                    if spot_uv_sides_disabled_count == len(spot_uv_sides_list):
                                                        pass
                                                    else:
                                                        try:
                                                            spot_uv_sides_select = driver.find_element(By.XPATH, "//select[@optionname='Spot UV Sides']")
                                                            spot_uv_sides_element = spot_uv_sides_select.find_element(By.XPATH, f".//option[text()='{spot_uv_sides_list[spot_uv_sides]}']")
                                                            spot_uv_sides_is_disabled = spot_uv_sides_element.get_attribute("disabled")
                                                            spot_uv_sides_style_display = spot_uv_sides_element.get_attribute("style")
                                                            
                                                            if spot_uv_sides_is_disabled is None and ("display: none" not in spot_uv_sides_style_display):
                                                                spot_uv_sides_ext = spot_uv_sides_list[spot_uv_sides]
                                                                spot_uv_sides_dropdown = driver.find_element(By.NAME, "Spot UV Sides")
                                                                spot_uv_sides_select = Select(spot_uv_sides_dropdown)
                                                                spot_uv_sides_select.select_by_visible_text(f"{spot_uv_sides_list[spot_uv_sides]}")
                                                            else:
                                                                spot_uv_sides_disabled_count += 1
                                                                continue
                                                        except:
                                                            continue                                         

                                                    scoring_options_list = all_dropdown_data[13]['Scoring Options']
                                                    scoring_option_disabled_count = 0
                                                    for scoring_options in range(0, len(scoring_options_list) + 1):
                                                        if scoring_option_disabled_count == len(scoring_options_list):
                                                            pass
                                                        else:
                                                            try:
                                                                scoring_options_select = driver.find_element(By.XPATH, "//select[@optionname='Scoring Options']")
                                                                scoring_options_element = scoring_options_select.find_element(By.XPATH, f"//option[text()='{scoring_options_list[scoring_options]}']")
                                                                scoring_options_is_disabled = scoring_options_element.get_attribute("disabled")
                                                                scoring_options_style_display = scoring_options_element.get_attribute("style")
                                                                
                                                                if scoring_options_is_disabled is None and ("display: none" not in scoring_options_style_display):
                                                                    scoring_options_ext = scoring_options_list[scoring_options]
                                                                    scoring_options_dropdown = driver.find_element(By.NAME, "Scoring Options")
                                                                    scoring_options_select = Select(scoring_options_dropdown)
                                                                    scoring_options_select.select_by_visible_text(f"{scoring_options_list[scoring_options]}")
                                                                else:
                                                                    scoring_option_disabled_count += 1
                                                                    continue                                    
                                                            except:
                                                                continue   

                                                        mailing_service_list = all_dropdown_data[14]["Mailing Service"]
                                                        mailing_service_disabled_count =0
                                                        for mailing_service in range(0, len(mailing_service_list) + 1):
                                                            if mailing_service_disabled_count == len(mailing_service_list):
                                                                pass
                                                            else:
                                                                try:
                                                                    mailing_service_select = driver.find_element(By.XPATH, "//select[@optionname='Mailing Service']")
                                                                    mailing_service_element = mailing_service_select.find_element(By.XPATH, f".//option[text()='{mailing_service_list[mailing_service]}']")
                                                                    mailing_service_is_disabled = mailing_service_element.get_attribute("disabled")
                                                                    mailing_service_style_display = mailing_service_element.get_attribute("style")
                                                                    if mailing_service_is_disabled is None and ("display: none" not in mailing_service_style_display):
                                                                        mailing_service_ext = mailing_service_list[mailing_service]
                                                                        mailing_service_dropdown = driver.find_element(By.NAME, "Mailing Service")
                                                                        mailing_service_select = Select(mailing_service_dropdown)
                                                                        mailing_service_select.select_by_visible_text(f"{mailing_service_list[mailing_service]}")
                                                                    else:
                                                                        mailing_service_disabled_count += 1
                                                                        continue
                                                                except:
                                                                    continue   
                                                            
                                                            business_card_slit_list = all_dropdown_data[15]["Business Card Slit"]
                                                            business_card_slit_disabled_count = 0
                                                            for business_card_slit in range(0, len(business_card_slit_list) + 1):
                                                                if business_card_slit_disabled_count == len(business_card_slit_list):
                                                                    pass
                                                                else:
                                                                    try:
                                                                        business_card_slit_select = driver.find_element(By.XPATH, "//select[@optionname='Business Card Slit']")
                                                                        business_card_slit_element = business_card_slit_select.find_element(By.XPATH, f".//option[text()='{business_card_slit_list[business_card_slit]}']")
                                                                        business_card_slit_is_disabled = business_card_slit_element.get_attribute("disabled")
                                                                        business_card_slit_style_display = business_card_slit_element.get_attribute("style")
                                                                        if business_card_slit_is_disabled is None and ("display: none" not in business_card_slit_style_display):
                                                                            business_card_slit_ext = business_card_slit_list[business_card_slit]
                                                                            business_card_slit_dropdown = driver.find_element(By.NAME, "Business Card Slit")
                                                                            business_card_slit_select = Select(business_card_slit_dropdown)
                                                                            business_card_slit_select.select_by_visible_text(f"{business_card_slit_list[business_card_slit]}")
                                                                        else:
                                                                            business_card_slit_disabled_count += 1
                                                                            continue
                                                                    except:
                                                                        continue
                                                                    
                                                                cd_slit_list = all_dropdown_data[16]["CD Slit"]
                                                                cd_slit_disabled_count = 0
                                                                for cd_slit in range(0, len(cd_slit_list) + 1):
                                                                    if cd_slit_disabled_count == len(cd_slit_list):
                                                                        pass
                                                                    else:
                                                                        try:
                                                                            cd_slit_select = driver.find_element(By.XPATH, "//select[@optionname='CD Slit']")
                                                                            cd_slit_element = cd_slit_select.find_element(By.XPATH, f".//option[text()='{cd_slit_list[cd_slit]}']")
                                                                            cd_slit_is_disabled = cd_slit_element.get_attribute("disabled")
                                                                            cd_slit_style_display = cd_slit_element.get_attribute("style")

                                                                            if cd_slit_is_disabled is None and ("display: none" not in cd_slit_style_display):
                                                                                cd_slit_ext = cd_slit_list[cd_slit]
                                                                                cd_slit_dropdown = driver.find_element(By.NAME, "CD Slit")
                                                                                cd_slit_select = Select(cd_slit_dropdown)
                                                                                cd_slit_select.select_by_visible_text(f"{cd_slit_list[cd_slit]}")
                                                                            else:
                                                                                cd_slit_disabled_count += 1
                                                                                continue
                                                                        except:
                                                                            continue
                                                                                                            

                                                                    print_turnaround_list = all_dropdown_data[17]['Print Turnaround']
                                                                    print_turnaround_disabled_count = 0
                                                                    for print_turnaround in range(0, len(print_turnaround_list) + 1):
                                                                        if print_turnaround_disabled_count == len(print_turnaround_list):
                                                                            pass
                                                                        else:
                                                                            try:
                                                                                print_turnaround_select = driver.find_element(By.XPATH, "//select[@optionname='Print Turnaround']")
                                                                                print_turnaround_element = print_turnaround_select.find_element(By.XPATH, f".//option[text()='{print_turnaround_list[print_turnaround]}']")
                                                                                print_turnaround_is_disabled = print_turnaround_element.get_attribute("disabled")
                                                                                print_turnaround_style_display = print_turnaround_element.get_attribute("style")

                                                                                if print_turnaround_is_disabled is None and ("display: none" not in print_turnaround_style_display):
                                                                                    print_turnaround_ext = print_turnaround_list[print_turnaround]
                                                                                    print_turnaround_dropdown = driver.find_element(By.NAME, "Print Turnaround")
                                                                                    print_turnaround_select = Select(print_turnaround_dropdown)
                                                                                    print_turnaround_select.select_by_visible_text(f"{print_turnaround_list[print_turnaround]}")
                                                                                else:
                                                                                    print_turnaround_disabled_count += 1
                                                                                    continue
                                                                            except:
                                                                                continue                                                

                                                                        time.sleep(10)
                                                                        total_price = driver.find_element(By.XPATH, "//input[@id='total-price-top']").get_attribute("value")
                                                                        main_data_dict = {}
                                                                        main_data_dict.update({"product_category":"Inline-Foil"})
                                                                        if type_ext != "":
                                                                            main_data_dict.update({"type":type_ext})
                                                                        
                                                                        if size_ext != "":
                                                                            main_data_dict.update({"size":size_ext})

                                                                        if quantity_ext != "":
                                                                            main_data_dict.update({"quantity":quantity_ext})

                                                                        if paper_type_ext != "":
                                                                            main_data_dict.update({"paper_type":paper_type_ext})

                                                                        if coating_type_ext != "":
                                                                            main_data_dict.update({"coating_type":coating_type_ext})

                                                                        if colors_ext != "":
                                                                            main_data_dict.update({"colors":colors_ext})

                                                                        if shape_ext != "":
                                                                            main_data_dict.update({"shape":shape_ext})

                                                                        if radius_of_corners_ext != "":
                                                                            main_data_dict.update({"radius_of_corners":radius_of_corners_ext})
                                                                        
                                                                        if drill_hole_ext != "":
                                                                            main_data_dict.update({"drill_hole":drill_hole_ext})
                                                                        
                                                                        if pockets_ext != "":
                                                                            main_data_dict.update({"pockets":pockets_ext})

                                                                        if product_orientation_ext != "":
                                                                            main_data_dict.update({"product_orientation":product_orientation_ext})

                                                                        if blank_envelopes_ext != "":
                                                                            main_data_dict.update({"blank_envelopes":blank_envelopes_ext})

                                                                        if spot_uv_sides_ext != "":
                                                                            main_data_dict.update({"spot_uv_sides":spot_uv_sides_ext})

                                                                        if scoring_options_ext != "":
                                                                            main_data_dict.update({"scoring_options":scoring_options_ext})
                                                                        
                                                                        if mailing_service_ext != "":
                                                                            main_data_dict.update({"mailing_service":mailing_service_ext})
                                                                        
                                                                        if business_card_slit_ext != "":
                                                                            main_data_dict.update({"business_card_slit":business_card_slit_ext})
                                                                        
                                                                        if cd_slit_ext != "":
                                                                            main_data_dict.update({"cd_slit":cd_slit_ext})

                                                                        if print_turnaround_ext != "":
                                                                            main_data_dict.update({"print_turnaround":print_turnaround_ext})

                                                                        main_data_dict.update({"total_price":total_price})

                                                                        try:
                                                                            response = driver.page_source
                                                                            soup = BeautifulSoup(response, 'html.parser')
                                                                            find_all_dropdown = soup.find_all('select',{"class":"option-select form-control"})
                                                                            if len(find_all_dropdown) + 3 == len(main_data_dict):
                                                                                if main_data_dict["print_turnaround"] != "":
                                                                                    if main_data_dict not in main_data_list:
                                                                                        print(total_price)
                                                                                        main_data_list.append(main_data_dict)
                                                                                        with open("inline_foil_data.json", 'w', encoding='utf-8') as j:
                                                                                            json.dump(main_data_list, j, indent=4)
                                                                        except:
                                                                            pass


