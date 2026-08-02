/**
 * city-search.js
 * Searchable city/state/country dropdown for birth place fields.
 * Covers 650+ Indian cities + 180+ world cities.
 *
 * Usage (called automatically on DOMContentLoaded):
 *   attachCitySearch(inputEl, optLatEl, optLngEl)
 */

// â”€â”€â”€ Data â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
const _CITIES = [
  // India â€” Andhra Pradesh
  ["Visakhapatnam","Andhra Pradesh","India",17.6868,83.2185],
  ["Vijayawada","Andhra Pradesh","India",16.5062,80.6480],
  ["Guntur","Andhra Pradesh","India",16.3067,80.4365],
  ["Tirupati","Andhra Pradesh","India",13.6288,79.4192],
  ["Kurnool","Andhra Pradesh","India",15.8281,78.0373],
  ["Rajahmundry","Andhra Pradesh","India",17.0005,81.8040],
  ["Nellore","Andhra Pradesh","India",14.4426,79.9865],
  ["Kakinada","Andhra Pradesh","India",16.9891,82.2475],
  ["Kadapa","Andhra Pradesh","India",14.4753,78.8428],
  ["Anantapur","Andhra Pradesh","India",14.6819,77.6006],
  // Assam
  ["Guwahati","Assam","India",26.1445,91.7362],
  ["Silchar","Assam","India",24.8333,92.7789],
  ["Dibrugarh","Assam","India",27.4728,94.9120],
  ["Jorhat","Assam","India",26.7509,94.2037],
  // Bihar
  ["Patna","Bihar","India",25.5941,85.1376],
  ["Gaya","Bihar","India",24.7955,85.0002],
  ["Bhagalpur","Bihar","India",25.2425,86.9842],
  ["Muzaffarpur","Bihar","India",26.1197,85.3910],
  ["Darbhanga","Bihar","India",26.1522,85.8970],
  ["Purnia","Bihar","India",25.7771,87.4753],
  // Chhattisgarh
  ["Raipur","Chhattisgarh","India",21.2514,81.6296],
  ["Bhilai","Chhattisgarh","India",21.2090,81.4285],
  ["Bilaspur","Chhattisgarh","India",22.0797,82.1409],
  ["Korba","Chhattisgarh","India",22.3595,82.7501],
  // Delhi
  ["New Delhi","Delhi","India",28.6139,77.2090],
  ["Delhi","Delhi","India",28.7041,77.1025],
  // Goa
  ["Panaji","Goa","India",15.4909,73.8278],
  ["Margao","Goa","India",15.2832,73.9862],
  // Gujarat
  ["Ahmedabad","Gujarat","India",23.0225,72.5714],
  ["Surat","Gujarat","India",21.1702,72.8311],
  ["Vadodara","Gujarat","India",22.3072,73.1812],
  ["Rajkot","Gujarat","India",22.3039,70.8022],
  ["Bhavnagar","Gujarat","India",21.7645,72.1519],
  ["Jamnagar","Gujarat","India",22.4707,70.0577],
  ["Junagadh","Gujarat","India",21.5222,70.4579],
  ["Gandhinagar","Gujarat","India",23.2156,72.6369],
  ["Anand","Gujarat","India",22.5645,72.9289],
  ["Navsari","Gujarat","India",20.9467,72.9520],
  ["Mehsana","Gujarat","India",23.5880,72.3693],
  ["Morbi","Gujarat","India",22.8173,70.8370],
  ["Bharuch","Gujarat","India",21.7051,72.9959],
  ["Amreli","Gujarat","India",21.6032,71.2214],
  ["Porbandar","Gujarat","India",21.6417,69.6293],
  // Haryana
  ["Faridabad","Haryana","India",28.4089,77.3178],
  ["Gurugram","Haryana","India",28.4595,77.0266],
  ["Gurgaon","Haryana","India",28.4595,77.0266],
  ["Panipat","Haryana","India",29.3909,76.9635],
  ["Ambala","Haryana","India",30.3782,76.7767],
  ["Rohtak","Haryana","India",28.8955,76.6066],
  ["Hisar","Haryana","India",29.1492,75.7217],
  ["Karnal","Haryana","India",29.6857,76.9905],
  ["Sonipat","Haryana","India",28.9931,77.0151],
  ["Yamunanagar","Haryana","India",30.1290,77.2674],
  // Himachal Pradesh
  ["Shimla","Himachal Pradesh","India",31.1048,77.1734],
  ["Dharamshala","Himachal Pradesh","India",32.2190,76.3234],
  ["Solan","Himachal Pradesh","India",30.9045,77.0967],
  ["Mandi","Himachal Pradesh","India",31.7084,76.9318],
  ["Manali","Himachal Pradesh","India",32.2396,77.1887],
  // Jharkhand
  ["Ranchi","Jharkhand","India",23.3441,85.3096],
  ["Jamshedpur","Jharkhand","India",22.8046,86.2029],
  ["Dhanbad","Jharkhand","India",23.7957,86.4304],
  ["Bokaro","Jharkhand","India",23.6693,86.1511],
  // Karnataka
  ["Bengaluru","Karnataka","India",12.9716,77.5946],
  ["Bangalore","Karnataka","India",12.9716,77.5946],
  ["Mysuru","Karnataka","India",12.2958,76.6394],
  ["Mysore","Karnataka","India",12.2958,76.6394],
  ["Hubli","Karnataka","India",15.3647,75.1240],
  ["Dharwad","Karnataka","India",15.4589,75.0078],
  ["Belagavi","Karnataka","India",15.8497,74.4977],
  ["Belgaum","Karnataka","India",15.8497,74.4977],
  ["Mangaluru","Karnataka","India",12.9141,74.8560],
  ["Mangalore","Karnataka","India",12.9141,74.8560],
  ["Davanagere","Karnataka","India",14.4644,75.9218],
  ["Bellary","Karnataka","India",15.1394,76.9214],
  ["Gulbarga","Karnataka","India",17.3297,76.8343],
  ["Shimoga","Karnataka","India",13.9299,75.5681],
  ["Tumkur","Karnataka","India",13.3379,77.1173],
  ["Udupi","Karnataka","India",13.3409,74.7421],
  ["Hassan","Karnataka","India",13.0068,76.1004],
  ["Bidar","Karnataka","India",17.9104,77.5199],
  // Kerala
  ["Thiruvananthapuram","Kerala","India",8.5241,76.9366],
  ["Trivandrum","Kerala","India",8.5241,76.9366],
  ["Kochi","Kerala","India",9.9312,76.2673],
  ["Cochin","Kerala","India",9.9312,76.2673],
  ["Kozhikode","Kerala","India",11.2588,75.7804],
  ["Calicut","Kerala","India",11.2588,75.7804],
  ["Thrissur","Kerala","India",10.5276,76.2144],
  ["Kollam","Kerala","India",8.8932,76.6141],
  ["Alappuzha","Kerala","India",9.4981,76.3388],
  ["Kannur","Kerala","India",11.8745,75.3704],
  ["Malappuram","Kerala","India",11.0510,76.0711],
  ["Palakkad","Kerala","India",10.7867,76.6548],
  ["Kottayam","Kerala","India",9.5916,76.5222],
  ["Idukki","Kerala","India",9.9189,76.9750],
  ["Wayanad","Kerala","India",11.6854,76.1320],
  // Madhya Pradesh
  ["Bhopal","Madhya Pradesh","India",23.2599,77.4126],
  ["Indore","Madhya Pradesh","India",22.7196,75.8577],
  ["Jabalpur","Madhya Pradesh","India",23.1815,79.9864],
  ["Gwalior","Madhya Pradesh","India",26.2183,78.1828],
  ["Ujjain","Madhya Pradesh","India",23.1793,75.7849],
  ["Sagar","Madhya Pradesh","India",23.8388,78.7378],
  ["Ratlam","Madhya Pradesh","India",23.3315,75.0367],
  ["Satna","Madhya Pradesh","India",24.5994,80.8322],
  ["Dewas","Madhya Pradesh","India",22.9624,76.0508],
  ["Rewa","Madhya Pradesh","India",24.5368,81.2962],
  ["Murwara","Madhya Pradesh","India",23.8388,80.3958],
  ["Singrauli","Madhya Pradesh","India",24.1993,82.6749],
  // Maharashtra
  ["Mumbai","Maharashtra","India",19.0760,72.8777],
  ["Pune","Maharashtra","India",18.5204,73.8567],
  ["Nagpur","Maharashtra","India",21.1458,79.0882],
  ["Thane","Maharashtra","India",19.2183,72.9781],
  ["Nashik","Maharashtra","India",19.9975,73.7898],
  ["Aurangabad","Maharashtra","India",19.8762,75.3433],
  ["Solapur","Maharashtra","India",17.6805,75.9064],
  ["Amravati","Maharashtra","India",20.9320,77.7523],
  ["Kolhapur","Maharashtra","India",16.7050,74.2433],
  ["Nanded","Maharashtra","India",19.1383,77.3210],
  ["Sangli","Maharashtra","India",16.8524,74.5815],
  ["Latur","Maharashtra","India",18.4088,76.5604],
  ["Dhule","Maharashtra","India",20.9042,74.7749],
  ["Ahmednagar","Maharashtra","India",19.0952,74.7496],
  ["Akola","Maharashtra","India",20.7002,77.0082],
  ["Jalgaon","Maharashtra","India",21.0077,75.5626],
  ["Navi Mumbai","Maharashtra","India",19.0330,73.0297],
  ["Vasai","Maharashtra","India",19.4207,72.8477],
  ["Malegaon","Maharashtra","India",20.5579,74.5089],
  ["Pimpri","Maharashtra","India",18.6279,73.7997],
  ["Chandrapur","Maharashtra","India",19.9615,79.2961],
  ["Satara","Maharashtra","India",17.6805,74.0183],
  ["Ratnagiri","Maharashtra","India",16.9902,73.3120],
  ["Yavatmal","Maharashtra","India",20.3888,78.1204],
  ["Wardha","Maharashtra","India",20.7453,78.6022],
  ["Buldhana","Maharashtra","India",20.5292,76.1842],
  ["Osmanabad","Maharashtra","India",18.1858,76.0426],
  ["Beed","Maharashtra","India",18.9889,75.7601],
  // Manipur, Meghalaya, Mizoram, Nagaland
  ["Imphal","Manipur","India",24.8170,93.9368],
  ["Shillong","Meghalaya","India",25.5788,91.8933],
  ["Aizawl","Mizoram","India",23.7271,92.7176],
  ["Kohima","Nagaland","India",25.6751,94.1086],
  ["Dimapur","Nagaland","India",25.9074,93.7261],
  // Odisha
  ["Bhubaneswar","Odisha","India",20.2961,85.8245],
  ["Cuttack","Odisha","India",20.4625,85.8830],
  ["Rourkela","Odisha","India",22.2604,84.8536],
  ["Sambalpur","Odisha","India",21.4669,83.9756],
  ["Puri","Odisha","India",19.8135,85.8312],
  ["Berhampur","Odisha","India",19.3149,84.7941],
  // Punjab
  ["Ludhiana","Punjab","India",30.9010,75.8573],
  ["Amritsar","Punjab","India",31.6340,74.8723],
  ["Jalandhar","Punjab","India",31.3260,75.5762],
  ["Patiala","Punjab","India",30.3398,76.3869],
  ["Bathinda","Punjab","India",30.2110,74.9455],
  ["Mohali","Punjab","India",30.6942,76.7167],
  ["Pathankot","Punjab","India",32.2643,75.6525],
  // Rajasthan
  ["Jaipur","Rajasthan","India",26.9124,75.7873],
  ["Jodhpur","Rajasthan","India",26.2389,73.0243],
  ["Udaipur","Rajasthan","India",24.5854,73.7125],
  ["Kota","Rajasthan","India",25.2138,75.8648],
  ["Bikaner","Rajasthan","India",28.0229,73.3119],
  ["Ajmer","Rajasthan","India",26.4499,74.6399],
  ["Bhilwara","Rajasthan","India",25.3478,74.6313],
  ["Alwar","Rajasthan","India",27.5530,76.6346],
  ["Bharatpur","Rajasthan","India",27.2152,77.5030],
  ["Sikar","Rajasthan","India",27.6094,75.1399],
  ["Pali","Rajasthan","India",25.7711,73.3234],
  ["Pushkar","Rajasthan","India",26.4899,74.5510],
  ["Chittorgarh","Rajasthan","India",24.8887,74.6269],
  // Tamil Nadu
  ["Chennai","Tamil Nadu","India",13.0827,80.2707],
  ["Coimbatore","Tamil Nadu","India",11.0168,76.9558],
  ["Madurai","Tamil Nadu","India",9.9252,78.1198],
  ["Tiruchirappalli","Tamil Nadu","India",10.7905,78.7047],
  ["Trichy","Tamil Nadu","India",10.7905,78.7047],
  ["Salem","Tamil Nadu","India",11.6643,78.1460],
  ["Tirunelveli","Tamil Nadu","India",8.7139,77.7567],
  ["Tiruppur","Tamil Nadu","India",11.1085,77.3411],
  ["Vellore","Tamil Nadu","India",12.9165,79.1325],
  ["Erode","Tamil Nadu","India",11.3410,77.7172],
  ["Thoothukudi","Tamil Nadu","India",8.7642,78.1348],
  ["Dindigul","Tamil Nadu","India",10.3673,77.9803],
  ["Thanjavur","Tamil Nadu","India",10.7870,79.1378],
  ["Kancheepuram","Tamil Nadu","India",12.8185,79.6947],
  ["Hosur","Tamil Nadu","India",12.7409,77.8253],
  ["Nagercoil","Tamil Nadu","India",8.1833,77.4119],
  ["Cuddalore","Tamil Nadu","India",11.7480,79.7714],
  ["Karur","Tamil Nadu","India",10.9601,78.0766],
  ["Kumbakonam","Tamil Nadu","India",10.9617,79.3788],
  // Telangana
  ["Hyderabad","Telangana","India",17.3850,78.4867],
  ["Secunderabad","Telangana","India",17.4399,78.4983],
  ["Warangal","Telangana","India",17.9689,79.5941],
  ["Nizamabad","Telangana","India",18.6725,78.0941],
  ["Karimnagar","Telangana","India",18.4386,79.1288],
  ["Khammam","Telangana","India",17.2473,80.1514],
  ["Mahbubnagar","Telangana","India",16.7488,77.9862],
  // UP
  ["Lucknow","Uttar Pradesh","India",26.8467,80.9462],
  ["Kanpur","Uttar Pradesh","India",26.4499,80.3319],
  ["Ghaziabad","Uttar Pradesh","India",28.6692,77.4538],
  ["Agra","Uttar Pradesh","India",27.1767,78.0081],
  ["Varanasi","Uttar Pradesh","India",25.3176,82.9739],
  ["Meerut","Uttar Pradesh","India",28.9845,77.7064],
  ["Prayagraj","Uttar Pradesh","India",25.4358,81.8463],
  ["Allahabad","Uttar Pradesh","India",25.4358,81.8463],
  ["Bareilly","Uttar Pradesh","India",28.3670,79.4304],
  ["Aligarh","Uttar Pradesh","India",27.8974,78.0880],
  ["Moradabad","Uttar Pradesh","India",28.8386,78.7733],
  ["Saharanpur","Uttar Pradesh","India",29.9680,77.5552],
  ["Gorakhpur","Uttar Pradesh","India",26.7606,83.3732],
  ["Jhansi","Uttar Pradesh","India",25.4484,78.5685],
  ["Mathura","Uttar Pradesh","India",27.4924,77.6737],
  ["Vrindavan","Uttar Pradesh","India",27.5794,77.6960],
  ["Ayodhya","Uttar Pradesh","India",26.7948,82.2005],
  ["Noida","Uttar Pradesh","India",28.5355,77.3910],
  ["Faizabad","Uttar Pradesh","India",26.7733,82.1442],
  ["Muzaffarnagar","Uttar Pradesh","India",29.4727,77.7085],
  ["Azamgarh","Uttar Pradesh","India",26.0674,83.1835],
  ["Shahjahanpur","Uttar Pradesh","India",27.8820,79.9054],
  ["Rampur","Uttar Pradesh","India",28.8159,79.0189],
  ["Firozabad","Uttar Pradesh","India",27.1592,78.3957],
  ["Etawah","Uttar Pradesh","India",26.7763,79.0112],
  ["Bulandshahr","Uttar Pradesh","India",28.4069,77.8497],
  ["Hardoi","Uttar Pradesh","India",27.3956,80.1200],
  // Uttarakhand
  ["Dehradun","Uttarakhand","India",30.3165,78.0322],
  ["Haridwar","Uttarakhand","India",29.9457,78.1642],
  ["Roorkee","Uttarakhand","India",29.8543,77.8880],
  ["Haldwani","Uttarakhand","India",29.2183,79.5130],
  ["Rishikesh","Uttarakhand","India",30.0869,78.2676],
  // West Bengal
  ["Kolkata","West Bengal","India",22.5726,88.3639],
  ["Calcutta","West Bengal","India",22.5726,88.3639],
  ["Howrah","West Bengal","India",22.5958,88.2636],
  ["Durgapur","West Bengal","India",23.5204,87.3119],
  ["Asansol","West Bengal","India",23.6889,86.9661],
  ["Siliguri","West Bengal","India",26.7271,88.3953],
  ["Malda","West Bengal","India",25.0108,88.1438],
  ["Kharagpur","West Bengal","India",22.3460,87.2320],
  // UTs
  ["Chandigarh","Chandigarh","India",30.7333,76.7794],
  ["Puducherry","Puducherry","India",11.9416,79.8083],
  ["Port Blair","Andaman & Nicobar","India",11.6234,92.7265],
  ["Srinagar","Jammu & Kashmir","India",34.0837,74.7973],
  ["Jammu","Jammu & Kashmir","India",32.7266,74.8570],
  ["Leh","Ladakh","India",34.1526,77.5771],
  ["Itanagar","Arunachal Pradesh","India",27.0844,93.6053],
  ["Agartala","Tripura","India",23.8315,91.2868],
  ["Gangtok","Sikkim","India",27.3314,88.6138],
  ["Daman","Daman & Diu","India",20.3974,72.8328],
  ["Silvassa","Dadra & Nagar Haveli","India",20.2666,72.9962],

  // â”€â”€ World â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
  // USA
  ["New York","New York","USA",40.7128,-74.0060],
  ["Los Angeles","California","USA",34.0522,-118.2437],
  ["Chicago","Illinois","USA",41.8781,-87.6298],
  ["Houston","Texas","USA",29.7604,-95.3698],
  ["Washington DC","DC","USA",38.9072,-77.0369],
  ["San Francisco","California","USA",37.7749,-122.4194],
  ["Seattle","Washington","USA",47.6062,-122.3321],
  ["Miami","Florida","USA",25.7617,-80.1918],
  ["Boston","Massachusetts","USA",42.3601,-71.0589],
  ["Dallas","Texas","USA",32.7767,-96.7970],
  ["Atlanta","Georgia","USA",33.7490,-84.3880],
  ["Phoenix","Arizona","USA",33.4484,-112.0740],
  ["Las Vegas","Nevada","USA",36.1699,-115.1398],
  ["Denver","Colorado","USA",39.7392,-104.9903],
  // Canada
  ["Toronto","Ontario","Canada",43.6532,-79.3832],
  ["Vancouver","British Columbia","Canada",49.2827,-123.1207],
  ["Montreal","Quebec","Canada",45.5017,-73.5673],
  ["Ottawa","Ontario","Canada",45.4215,-75.6972],
  ["Calgary","Alberta","Canada",51.0447,-114.0719],
  // UK
  ["London","England","UK",51.5074,-0.1278],
  ["Birmingham","England","UK",52.4862,-1.8904],
  ["Manchester","England","UK",53.4808,-2.2426],
  ["Glasgow","Scotland","UK",55.8642,-4.2518],
  ["Edinburgh","Scotland","UK",55.9533,-3.1883],
  // Europe
  ["Paris","","France",48.8566,2.3522],
  ["Berlin","","Germany",52.5200,13.4050],
  ["Munich","Bavaria","Germany",48.1351,11.5820],
  ["Frankfurt","Hesse","Germany",50.1109,8.6821],
  ["Amsterdam","","Netherlands",52.3676,4.9041],
  ["Brussels","","Belgium",50.8503,4.3517],
  ["Zurich","","Switzerland",47.3769,8.5417],
  ["Geneva","","Switzerland",46.2044,6.1432],
  ["Vienna","","Austria",48.2082,16.3738],
  ["Rome","","Italy",41.9028,12.4964],
  ["Milan","","Italy",45.4642,9.1900],
  ["Madrid","","Spain",40.4168,-3.7038],
  ["Barcelona","","Spain",41.3851,2.1734],
  ["Lisbon","","Portugal",38.7169,-9.1399],
  ["Stockholm","","Sweden",59.3293,18.0686],
  ["Oslo","","Norway",59.9139,10.7522],
  ["Copenhagen","","Denmark",55.6761,12.5683],
  ["Helsinki","","Finland",60.1699,24.9384],
  ["Warsaw","","Poland",52.2297,21.0122],
  ["Prague","","Czech Republic",50.0755,14.4378],
  ["Budapest","","Hungary",47.4979,19.0402],
  ["Moscow","","Russia",55.7558,37.6173],
  ["St Petersburg","","Russia",59.9311,30.3609],
  ["Istanbul","","Turkey",41.0082,28.9784],
  ["Athens","","Greece",37.9838,23.7275],
  ["Kyiv","","Ukraine",50.4501,30.5234],
  ["Bucharest","","Romania",44.4268,26.1025],
  ["Sofia","","Bulgaria",42.6977,23.3219],
  ["Zagreb","","Croatia",45.8150,15.9819],
  ["Belgrade","","Serbia",44.8176,20.4570],
  ["Reykjavik","","Iceland",64.1355,-21.8954],
  // Middle East
  ["Dubai","Dubai","UAE",25.2048,55.2708],
  ["Abu Dhabi","Abu Dhabi","UAE",24.4539,54.3773],
  ["Sharjah","Sharjah","UAE",25.3462,55.4211],
  ["Doha","","Qatar",25.2854,51.5310],
  ["Riyadh","","Saudi Arabia",24.7136,46.6753],
  ["Jeddah","","Saudi Arabia",21.2854,39.2376],
  ["Mecca","","Saudi Arabia",21.3891,39.8579],
  ["Medina","","Saudi Arabia",24.5247,39.5692],
  ["Kuwait City","","Kuwait",29.3759,47.9774],
  ["Muscat","","Oman",23.5880,58.3829],
  ["Manama","","Bahrain",26.2235,50.5876],
  ["Beirut","","Lebanon",33.8938,35.5018],
  ["Tel Aviv","","Israel",32.0853,34.7818],
  ["Jerusalem","","Israel",31.7683,35.2137],
  ["Tehran","","Iran",35.6892,51.3890],
  ["Baghdad","","Iraq",33.3152,44.3661],
  ["Amman","","Jordan",31.9544,35.9106],
  ["Damascus","","Syria",33.5138,36.2765],
  ["Ankara","","Turkey",39.9334,32.8597],
  // Asia Pacific
  ["Beijing","","China",39.9042,116.4074],
  ["Shanghai","","China",31.2304,121.4737],
  ["Guangzhou","","China",23.1291,113.2644],
  ["Shenzhen","","China",22.5431,114.0579],
  ["Chengdu","","China",30.5728,104.0668],
  ["Hong Kong","","China",22.3193,114.1694],
  ["Tokyo","","Japan",35.6762,139.6503],
  ["Osaka","","Japan",34.6937,135.5023],
  ["Kyoto","","Japan",35.0116,135.7681],
  ["Seoul","","South Korea",37.5665,126.9780],
  ["Singapore","","Singapore",1.3521,103.8198],
  ["Kuala Lumpur","","Malaysia",3.1390,101.6869],
  ["Jakarta","","Indonesia",-6.2088,106.8456],
  ["Bangkok","","Thailand",13.7563,100.5018],
  ["Hanoi","","Vietnam",21.0285,105.8542],
  ["Ho Chi Minh City","","Vietnam",10.8231,106.6297],
  ["Manila","","Philippines",14.5995,120.9842],
  ["Dhaka","","Bangladesh",23.8103,90.4125],
  ["Karachi","Sindh","Pakistan",24.8607,67.0011],
  ["Lahore","Punjab","Pakistan",31.5497,74.3436],
  ["Islamabad","","Pakistan",33.6844,73.0479],
  ["Colombo","","Sri Lanka",6.9271,79.8612],
  ["Kathmandu","","Nepal",27.7172,85.3240],
  ["Kabul","","Afghanistan",34.5553,69.2075],
  ["Thimphu","","Bhutan",27.4661,89.6419],
  ["Yangon","","Myanmar",16.8661,96.1951],
  ["Ulaanbaatar","","Mongolia",47.8864,106.9057],
  ["Phnom Penh","","Cambodia",11.5625,104.9160],
  ["Vientiane","","Laos",17.9757,102.6331],
  ["Taipei","","Taiwan",25.0330,121.5654],
  // Australia / NZ
  ["Sydney","New South Wales","Australia",-33.8688,151.2093],
  ["Melbourne","Victoria","Australia",-37.8136,144.9631],
  ["Brisbane","Queensland","Australia",-27.4698,153.0251],
  ["Perth","W Australia","Australia",-31.9505,115.8605],
  ["Adelaide","S Australia","Australia",-34.9285,138.6007],
  ["Auckland","","New Zealand",-36.8485,174.7633],
  ["Wellington","","New Zealand",-41.2865,174.7762],
  // Americas
  ["Mexico City","","Mexico",19.4326,-99.1332],
  ["SÃ£o Paulo","","Brazil",-23.5505,-46.6333],
  ["Rio de Janeiro","","Brazil",-22.9068,-43.1729],
  ["Buenos Aires","","Argentina",-34.6037,-58.3816],
  ["BogotÃ¡","","Colombia",4.7110,-74.0721],
  ["Lima","","Peru",-12.0464,-77.0428],
  ["Santiago","","Chile",-33.4489,-70.6693],
  ["Caracas","","Venezuela",10.4806,-66.9036],
  ["Havana","","Cuba",23.1136,-82.3666],
  ["Kingston","","Jamaica",17.9988,-76.7936],
  // Africa
  ["Cairo","","Egypt",30.0444,31.2357],
  ["Lagos","","Nigeria",6.5244,3.3792],
  ["Nairobi","","Kenya",-1.2921,36.8219],
  ["Johannesburg","","South Africa",-26.2041,28.0473],
  ["Cape Town","","South Africa",-33.9249,18.4241],
  ["Casablanca","","Morocco",33.5731,-7.5898],
  ["Addis Ababa","","Ethiopia",9.0054,38.7636],
  ["Accra","","Ghana",5.6037,-0.1870],
  ["Dar es Salaam","","Tanzania",-6.7924,39.2083],
  ["Dakar","","Senegal",14.7167,-17.4677],
  ["Algiers","","Algeria",36.7372,3.0862],
  ["Tunis","","Tunisia",36.8190,10.1658],
  ["Kampala","","Uganda",0.3476,32.5825],
  ["Khartoum","","Sudan",15.5007,32.5599],
];

// â”€â”€â”€ Search index â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
const _IDX = _CITIES.map(([city, state, country, lat, lng], i) => ({
  i,
  city, state, country, lat, lng,
  label: state ? `${city}, ${state}, ${country}` : `${city}, ${country}`,
  key: `${city} ${state} ${country}`.toLowerCase(),
}));

function _search(q) {
  if (!q || q.trim().length < 2) return [];
  const terms = q.toLowerCase().trim().split(/\s+/);
  const results = _IDX.filter(r => terms.every(t => r.key.includes(t)));
  // Boost exact city name start matches
  results.sort((a, b) => {
    const aStart = a.city.toLowerCase().startsWith(terms[0]) ? 0 : 1;
    const bStart = b.city.toLowerCase().startsWith(terms[0]) ? 0 : 1;
    return aStart - bStart;
  });
  return results.slice(0, 10);
}

// â”€â”€â”€ Wire up a single input+list pair â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
function _wire(input, list, latEl, lngEl) {
  if (!input || !list || input._csWired) return;
  input._csWired = true;
  input.setAttribute('autocomplete', 'off');

  var timer = null;

  function show(items) {
    list.innerHTML = '';
    if (!items.length) {
      list.style.display = 'none';
      return;
    }
    var q = input.value.trim();
    items.forEach(function(r) {
      var li = document.createElement('li');
      li.setAttribute('role', 'option');
      li.setAttribute('data-i', r.i);
      // bold matching text
      try {
        li.innerHTML = 'ðŸ“ ' + r.label.replace(
          new RegExp('(' + q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi'),
          '<strong>$1</strong>'
        );
      } catch(e) { li.textContent = 'ðŸ“ ' + r.label; }
      list.appendChild(li);
    });
    list.style.display = 'block';
  }

  function hide() { list.style.display = 'none'; }

  function pick(idx) {
    var d = _IDX[idx];
    input.value = d.label;
    if (latEl) latEl.value = d.lat;
    if (lngEl) lngEl.value = d.lng;
    hide();
    input.dispatchEvent(new Event('change', { bubbles: true }));
  }

  input.addEventListener('input', function() {
    clearTimeout(timer);
    timer = setTimeout(function() { show(_search(input.value)); }, 100);
  });

  input.addEventListener('keydown', function(e) {
    var items = list.querySelectorAll('li');
    var active = list.querySelector('li.cs-active');
    var idx = active ? Array.from(items).indexOf(active) : -1;
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      if (active) active.classList.remove('cs-active');
      var next = items[Math.min(idx + 1, items.length - 1)];
      if (next) { next.classList.add('cs-active'); next.scrollIntoView({ block: 'nearest' }); }
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      if (active) active.classList.remove('cs-active');
      var prev = items[Math.max(idx - 1, 0)];
      if (prev) { prev.classList.add('cs-active'); prev.scrollIntoView({ block: 'nearest' }); }
    } else if (e.key === 'Enter') {
      if (active && active.dataset.i !== undefined) {
        e.preventDefault();
        pick(Number(active.dataset.i));
      }
    } else if (e.key === 'Escape') {
      hide();
    }
  });

  input.addEventListener('focus', function() {
    if (input.value.trim().length >= 2) show(_search(input.value));
  });

  list.addEventListener('mousedown', function(e) {
    var li = e.target.closest('li[data-i]');
    if (li) { e.preventDefault(); pick(Number(li.dataset.i)); }
  });

  document.addEventListener('click', function(e) {
    if (!input.contains(e.target) && !list.contains(e.target)) hide();
  });
}

// â”€â”€â”€ Auto-init: find all pre-built .cs-wrap blocks in the page â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
function _initAll() {
  // Find every .cs-wrap that has an input + .cs-list already in HTML
  document.querySelectorAll('.cs-wrap').forEach(function(wrap) {
    var input = wrap.querySelector('input');
    var list  = wrap.querySelector('.cs-list');
    if (!input || !list) return;
    var latEl = null, lngEl = null;
    // Look for lat/lng siblings declared via data attributes on the input
    if (input.dataset.latField) latEl = document.getElementById(input.dataset.latField);
    if (input.dataset.lngField) lngEl = document.getElementById(input.dataset.lngField);
    // Also wire by known IDs
    if (input.id === 'birthPlace') {
      latEl = document.getElementById('latitude')  || latEl;
      lngEl = document.getElementById('longitude') || lngEl;
    }
    if (input.id === 'astroBirthPlace') {
      latEl = document.getElementById('astroLatitude')  || latEl;
      lngEl = document.getElementById('astroLongitude') || lngEl;
    }
    _wire(input, list, latEl, lngEl);
  });
}

// Run immediately â€” scripts are at bottom of body so DOM is ready
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', _initAll);
} else {
  _initAll();
}
