import csv, sys
src = sys.argv[1] if len(sys.argv)>1 else "data/raw/caips_master.csv"
out = sys.argv[2] if len(sys.argv)>2 else "data"
rows=list(csv.DictReader(open(src,encoding='utf-8-sig')))
crops=[k[5:] for k in rows[0] if k.startswith('Crop_')]
CAT={}
def put(cat,names):
    for n in names.split(): CAT[n]=cat
put('Cereals & grains','Maize Sorghum Millet Rice Wheat Barley Oats Amaranth_grain Quinoa Chia Sweet_corn_baby_corn Teff')
put('Pulses & legumes','Beans Green_grams Cowpeas Pigeon_peas Chickpeas Garden_peas Dolichos_lablab Snow_peas_sugar_snaps Bambara_nuts Lentils Butter_beans_lima Runner_beans')
put('Oil crops','Sacha_inchi Soya Groundnuts Sunflower Simsim Canola Oil_palm Coconut Castor Jojoba Safflower Linseed Moringa Jatropha')
put('Roots & tubers','Cassava Sweet_potato Irish_potato Arrowroots Yams')
put('Industrial & cash crops','Cocoa Tea Coffee Sugarcane Cotton Sisal Pyrethrum Tobacco Miraa Muguka Stevia Bamboo Mulberry_sericulture Aloe_vera')
put('Gums & resins','Gum_arabic_resins Gum_talha_Acacia_seyal Myrrh_Commiphora Frankincense_Boswellia')
put('Nuts','Macadamia Cashew Pecan')
put('Fruits','Avocado Mango Banana Pineapple Apple Citrus Pawpaw Passion_fruit Watermelon Pomegranate Strawberries Tree_tomato Date_palm Guava Jackfruit Pears Plums Peaches Loquat Grapes Dragon_fruit Blueberries Raspberries Cape_gooseberry Soursop Custard_apple Figs Kiwi Sweet_melon Lychee')
put('Vegetables','Tomatoes Onions Cabbages_kale Leafy_vegetables_ALVs Carrots French_beans Chillies Garlic Leeks Capsicum Cucumber Courgette Brinjal Okra Asian_vegetables Pumpkin Butternut Spinach Lettuce Beetroot Broccoli_cauliflower Asparagus Celery Radish Turnip Swiss_chard Rhubarb Brussels_sprouts Spring_onions')
put('Herbs & spices','Basil Coriander_dhania Mint Parsley Dill Rosemary Thyme Lemongrass Ginger Turmeric Black_pepper Cloves Cinnamon Vanilla Cardamom Paprika Birds_eye_chilli Nutmeg Fenugreek Cumin Oregano Sage Chives')
put('Essential oils & medicinal','Mukombero_Mondia_whitei Lavender Chamomile Rose_geranium Tea_tree Citronella Vetiver Artemisia Roselle_hibiscus')
put('Mushrooms','Mushrooms_oyster Mushrooms_button')
put('Fodder & pasture','Napier_grass Brachiaria Rhodes_grass Lucerne Desmodium Leucaena Gliricidia Calliandra Kikuyu_grass')
put('Trees & agroforestry','Neem Melia_volkensii Grevillea Eucalyptus Prunus_africana Baobab Casuarina Cypress Pine Croton_megalocarpus Tamarind')
put('Floriculture & ornamentals','Cut_flowers Roses Carnations Chrysanthemums Alstroemeria Gypsophila Hypericum Summer_flowers Lilies_and_bulbs Proteas Tuberose Cut_foliage Flower_cuttings_young_plants Potted_and_indoor_foliage Orchids Succulents_and_cacti Ornamental_nursery_landscaping')
miss=[c for c in crops if c not in CAT]; assert not miss, miss
NICE={'Gum_arabic_resins':'Gum arabic (Acacia senegal)','Gum_talha_Acacia_seyal':'Gum talha (yellow acacia, A. seyal)','Broccoli_cauliflower':'Broccoli & cauliflower','Snow_peas_sugar_snaps':'Snow peas, sugar snaps & mange tout','Cut_flowers':'Cut flowers (general)','Butter_beans_lima':'Butter beans (lima)','Coriander_dhania':'Coriander (dhania)','Leafy_vegetables_ALVs':'Leafy vegetables (ALVs)','Birds_eye_chilli':"Bird's eye chilli",'Roselle_hibiscus':'Roselle (hibiscus)','Myrrh_Commiphora':'Myrrh (Commiphora)','Flower_cuttings_young_plants':'Flower cuttings & young plants','Ornamental_nursery_landscaping':'Ornamental nursery & landscaping','Mukombero_Mondia_whitei':'Mukombero, VOFA white ginger (Mondia whitei)','Sacha_inchi':'Sacha inchi','Frankincense_Boswellia':'Frankincense (Boswellia)'}
nice=lambda c:NICE.get(c,c.replace('_and_',' & ').replace('_',' '))
disp=lambda c:c.replace('Tharaka_Nithi','Tharaka Nithi')
order=['Cereals & grains','Pulses & legumes','Oil crops','Roots & tubers','Vegetables','Fruits','Nuts','Herbs & spices','Essential oils & medicinal','Mushrooms','Industrial & cash crops','Gums & resins','Floriculture & ornamentals','Fodder & pasture','Trees & agroforestry']
crops=sorted(crops,key=lambda c:(order.index(CAT[c]),crops.index(c)))
rows=sorted(rows,key=lambda r:disp(r['County']))
# 1 sites
sc=[('county','County'),('ward','Ward'),('site','Descriptio'),('location_accuracy','Geo_status'),('caip_value_chains','VC2_Value_chains'),('status_notes','Status_note'),('aez_zones','AEZ_Zones'),('aez_potential','AEZ_Potential'),('aez_suitable_crops_summary','AEZ_Suitable_Crops'),('afa_edible_oil_project','AFA_Edible_Oil_Project'),('kalro_centre_in_county','KALRO_Centre_in_County'),('vc_dairy','Dairy'),('vc_poultry','Poultry'),('vc_tubers','Tubers'),('vc_cereals','Cereals'),('vc_avocado','Avocado'),('vc_oilseeds','Oilseeds_Soya_Sunflower'),('site_identified','VC'),('sources','Source')]
with open(f'{out}/caip_sites.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh); w.writerow([a for a,_ in sc])
    for r in rows:
        v=[disp(r[k]) if k=='County' else ('no' if r[k]=='Not yet identified' else 'yes') if k=='VC' else r[k] for _,k in sc]
        w.writerow(v)
# 2 wide matrix
with open(f'{out}/crop_suitability_matrix.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh); w.writerow(['county','aez_potential']+[nice(c) for c in crops])
    for r in rows: w.writerow([disp(r['County']),r['AEZ_Potential']]+[r['Crop_'+c] for c in crops])
# 3 long
LBL={'S':'Suitable','M':'Marginal','I':'Irrigation only','C':'Controlled environment'}
with open(f'{out}/crop_suitability_long.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh); w.writerow(['county','crop','category','code','rating'])
    for r in rows:
        for c in crops:
            v=r['Crop_'+c]
            if v: w.writerow([disp(r['County']),nice(c),CAT[c],v,LBL[v]])
# 4 crop list
with open(f'{out}/crop_list.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh); w.writerow(['crop','category','suitable','marginal','irrigation_only','controlled_env','counties_suitable'])
    for c in crops:
        cnt={k:sum(r['Crop_'+c]==k for r in rows) for k in 'SMIC'}
        w.writerow([nice(c),CAT[c],cnt['S'],cnt['M'],cnt['I'],cnt['C'],'; '.join(disp(r['County']) for r in rows if r['Crop_'+c]=='S')])
print(len(crops),'crops', len(set(CAT[c] for c in crops)),'categories')

# ---- JSON outputs for websites, apps and other projects ----
import json, os, datetime
jdir=os.path.join(out,'json'); os.makedirs(jdir,exist_ok=True)
slug=lambda t:''.join(ch if ch.isalnum() else '-' for ch in t.lower()).strip('-').replace('--','-')
meta={'name':'Kenya Crop Suitability Database','version':datetime.date.today().isoformat(),
      'counties':len(rows),'crops':len(crops),'categories':order,
      'rating_codes':{k:v for k,v in LBL.items()},
      'source':'https://github.com/joechoka/Kenya-Crop-Suitability-Database',
      'caveat':'Crop ratings are a first screen from agro-ecological zoning plus KALRO and AFA guidance; verify locally before investment or credit decisions.'}
counties=[]
for r in rows:
    ratings={LBL[k]:[nice(c) for c in crops if r['Crop_'+c]==k] for k in 'SMIC'}
    counties.append({'county':disp(r['County']),'slug':slug(disp(r['County'])),
        'caip':{'ward':r['Ward'] or None,'site':r['Descriptio'] or None,'site_identified':r['VC']!='Not yet identified',
                'value_chains':r['VC2_Value_chains'] or None,'status_notes':r['Status_note'] or None},
        'aez':{'zones':r['AEZ_Zones'],'potential':r['AEZ_Potential']},
        'afa_edible_oil_project':r['AFA_Edible_Oil_Project']=='Yes',
        'kalro_centre':r['KALRO_Centre_in_County'],
        'crops':ratings})
cropobjs=[]
for c in crops:
    cropobjs.append({'crop':nice(c),'slug':slug(nice(c)),'category':CAT[c],
        'counties':{LBL[k]:[disp(r['County']) for r in rows if r['Crop_'+c]==k] for k in 'SMIC'}})
for name,obj in (('meta.json',meta),('counties.json',counties),('crops.json',cropobjs)):
    json.dump(obj,open(os.path.join(jdir,name),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('json written')
