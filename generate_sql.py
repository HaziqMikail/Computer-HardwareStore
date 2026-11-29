# Python script to generate SQL inserts for ~105 realistic hardware store products with direct web image links
import json

products = [
    # --- LAPTOPS (10) ---
    {
        "name": "ASUS ROG Zephyrus G14 (2024)",
        "category": "Laptops",
        "price": 7999.00,
        "stock": 14,
        "specs": "CPU: AMD Ryzen 9 8945HS, GPU: RTX 4070 8GB, RAM: 32GB LPDDR5X, Display: 14\" 3K OLED 120Hz, Storage: 1TB NVMe Gen4",
        "image_path": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Lenovo Legion Pro 7i Gen 9",
        "category": "Laptops",
        "price": 10499.00,
        "stock": 8,
        "specs": "CPU: Intel Core i9-14900HX, GPU: RTX 4080 12GB, RAM: 32GB DDR5, Display: 16\" WQXGA 240Hz, Storage: 2TB NVMe SSD",
        "image_path": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Apple MacBook Pro 16\" M3 Max",
        "category": "Laptops",
        "price": 14999.00,
        "stock": 5,
        "specs": "Chip: Apple M3 Max (16-core CPU/40-core GPU), RAM: 48GB Unified, Display: 16.2\" Liquid Retina XDR, Storage: 1TB SSD",
        "image_path": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Apple MacBook Air 15\" M3",
        "category": "Laptops",
        "price": 5999.00,
        "stock": 20,
        "specs": "Chip: Apple M3 8-core CPU, RAM: 16GB Unified, Display: 15.3\" Liquid Retina, Storage: 512GB SSD, Weight: 1.51kg",
        "image_path": "https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Dell XPS 16 (9640)",
        "category": "Laptops",
        "price": 8999.00,
        "stock": 11,
        "specs": "CPU: Intel Core Ultra 7 155H, GPU: RTX 4060 8GB, RAM: 32GB LPDDR5X, Display: 16.3\" 4K+ OLED Touch, Storage: 1TB SSD",
        "image_path": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Acer Predator Helios 16",
        "category": "Laptops",
        "price": 6899.00,
        "stock": 15,
        "specs": "CPU: Intel Core i7-14700HX, GPU: RTX 4070 8GB, RAM: 16GB DDR5, Display: 16\" WQXGA 240Hz, Storage: 1TB NVMe",
        "image_path": "https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "HP OMEN Transcend 14",
        "category": "Laptops",
        "price": 6499.00,
        "stock": 9,
        "specs": "CPU: Intel Core Ultra 7 155H, GPU: RTX 4060 8GB, RAM: 16GB LPDDR5X, Display: 14\" 2.8K 120Hz OLED, Weight: 1.63kg",
        "image_path": "https://images.unsplash.com/photo-1531297484001-80022131f5a1?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASUS Zenbook 14 OLED",
        "category": "Laptops",
        "price": 4699.00,
        "stock": 25,
        "specs": "CPU: Intel Core Ultra 5 125H, GPU: Intel Arc Graphics, RAM: 16GB LPDDR5X, Display: 14\" 3K OLED 120Hz, Storage: 512GB SSD",
        "image_path": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Razer Blade 16 (2024)",
        "category": "Laptops",
        "price": 13999.00,
        "stock": 4,
        "specs": "CPU: Intel Core i9-14900HX, GPU: RTX 4090 16GB, RAM: 32GB DDR5 5600MHz, Display: 16\" Dual-Mode Mini-LED, Storage: 2TB SSD",
        "image_path": "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI Katana 15 B13VGK",
        "category": "Laptops",
        "price": 4899.00,
        "stock": 18,
        "specs": "CPU: Intel Core i7-13620H, GPU: RTX 4070 8GB, RAM: 16GB DDR5, Display: 15.6\" FHD 144Hz, Storage: 1TB NVMe SSD",
        "image_path": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=500&auto=format&fit=crop&q=80"
    },

    # --- DESKTOP PCS (10) ---
    {
        "name": "Alienware Aurora R16 Gaming Desktop",
        "category": "Desktop PCs",
        "price": 11299.00,
        "stock": 6,
        "specs": "CPU: Intel Core i7-14700KF, GPU: NVIDIA RTX 4070 Ti Super 16GB, RAM: 32GB DDR5, Liquid Cooled, Storage: 1TB NVMe Gen4",
        "image_path": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Corsair Vengeance i7500 Workstation",
        "category": "Desktop PCs",
        "price": 14599.00,
        "stock": 3,
        "specs": "CPU: Intel Core i9-14900K, GPU: RTX 4080 Super 16GB, RAM: 64GB DDR5 RGB, Storage: 2TB PCIe 4.0 SSD, Case: 4000D Airflow",
        "image_path": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "HP OMEN 45L Gaming Desktop",
        "category": "Desktop PCs",
        "price": 12899.00,
        "stock": 5,
        "specs": "CPU: Intel Core i9-13900K, GPU: RTX 4080 16GB, Cryo Chamber Liquid Cooling, RAM: 32GB HyperX DDR5, Storage: 2TB SSD",
        "image_path": "https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI MEG Trident X2",
        "category": "Desktop PCs",
        "price": 16999.00,
        "stock": 2,
        "specs": "CPU: Intel Core i9-14900KF, GPU: RTX 4090 24GB, HMI 2.0 Touch Screen, RAM: 64GB DDR5, Storage: 2TB NVMe + 2TB HDD",
        "image_path": "https://images.unsplash.com/photo-1616588589676-62b3bd4ff6d2?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASUS ROG Strix G16CHR",
        "category": "Desktop PCs",
        "price": 7499.00,
        "stock": 10,
        "specs": "CPU: Intel Core i7-14700F, GPU: RTX 4060 Ti 8GB, RAM: 16GB DDR5, Storage: 1TB PCIe 4.0 SSD, Aura Sync RGB",
        "image_path": "https://images.unsplash.com/photo-1547082299-de196ea013d6?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Lenovo Legion Tower 7i",
        "category": "Desktop PCs",
        "price": 9999.00,
        "stock": 8,
        "specs": "CPU: Intel Core i7-14700KF, GPU: RTX 4070 Super 12GB, RAM: 32GB DDR5, Storage: 1TB SSD, 34L Chassis with ARGB",
        "image_path": "https://images.unsplash.com/photo-1526738549149-8e07eca6c147?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "NZXT Player Two Prime PC",
        "category": "Desktop PCs",
        "price": 8299.00,
        "stock": 7,
        "specs": "CPU: AMD Ryzen 7 7700X, GPU: RTX 4070 Ti 12GB, Cooler: Kraken 240, RAM: 32GB DDR5 6000MHz, Storage: 1TB NVMe",
        "image_path": "https://images.unsplash.com/photo-1591488320449-011701bb6704?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "CyberPowerPC Luxe AMD Custom",
        "category": "Desktop PCs",
        "price": 5999.00,
        "stock": 12,
        "specs": "CPU: AMD Ryzen 5 7600, GPU: Radeon RX 7700 XT 12GB, RAM: 16GB DDR5, Storage: 1TB Gen4 SSD, Tempered Glass Case",
        "image_path": "https://images.unsplash.com/photo-1587202372634-32705e3bf49c?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Apple Mac Studio M2 Max",
        "category": "Desktop PCs",
        "price": 9499.00,
        "stock": 6,
        "specs": "Chip: Apple M2 Max 12-core CPU/30-core GPU, RAM: 32GB Unified, Storage: 512GB SSD, Compact Aluminum Form Factor",
        "image_path": "https://images.unsplash.com/photo-1550745165-9bc0b252726f?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Apple Mac mini M2 Pro",
        "category": "Desktop PCs",
        "price": 5599.00,
        "stock": 15,
        "specs": "Chip: Apple M2 Pro 10-core CPU/16-core GPU, RAM: 16GB Unified, Storage: 512GB SSD, 4x Thunderbolt 4 Ports",
        "image_path": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=500&auto=format&fit=crop&q=80"
    },

    # --- PROCESSORS (CPUS) (10) ---
    {
        "name": "Intel Core i9-14900KS Processor",
        "category": "Processors",
        "price": 3199.00,
        "stock": 8,
        "specs": "Cores: 24 (8P + 16E), Threads: 32, Max Boost: 6.2 GHz, Socket: LGA1700, Cache: 36MB Intel Smart Cache",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "AMD Ryzen 7 7800X3D Processor",
        "category": "Processors",
        "price": 1949.00,
        "stock": 25,
        "specs": "Cores: 8, Threads: 16, Boost Clock: 5.0 GHz, 3D V-Cache: 96MB L3, Socket: AM5, TDP: 120W (Best for Gaming)",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "AMD Ryzen 9 7950X3D Processor",
        "category": "Processors",
        "price": 2899.00,
        "stock": 10,
        "specs": "Cores: 16, Threads: 32, Boost Clock: 5.7 GHz, Cache: 128MB L3, Socket: AM5, Architecture: Zen 4",
        "image_path": "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Intel Core i7-14700K Processor",
        "category": "Processors",
        "price": 1999.00,
        "stock": 18,
        "specs": "Cores: 20 (8P + 12E), Threads: 28, Max Turbo: 5.6 GHz, Socket: LGA1700, Integrated GPU: Intel UHD 770",
        "image_path": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "AMD Ryzen 9 7900X Processor",
        "category": "Processors",
        "price": 1899.00,
        "stock": 14,
        "specs": "Cores: 12, Threads: 24, Boost Clock: 5.6 GHz, Cache: 64MB L3, Socket: AM5, TDP: 170W",
        "image_path": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Intel Core i5-14600K Processor",
        "category": "Processors",
        "price": 1449.00,
        "stock": 30,
        "specs": "Cores: 14 (6P + 8E), Threads: 20, Max Turbo: 5.3 GHz, Socket: LGA1700, Unlocked for Overclocking",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "AMD Ryzen 5 7600X Processor",
        "category": "Processors",
        "price": 1099.00,
        "stock": 22,
        "specs": "Cores: 6, Threads: 12, Boost Clock: 5.3 GHz, Cache: 32MB L3, Socket: AM5, PCIe 5.0 Ready",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Intel Core i5-13400F Processor",
        "category": "Processors",
        "price": 899.00,
        "stock": 35,
        "specs": "Cores: 10 (6P + 4E), Threads: 16, Max Turbo: 4.6 GHz, Socket: LGA1700, TDP: 65W, Great Budget Performer",
        "image_path": "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "AMD Ryzen 7 5700X3D Processor",
        "category": "Processors",
        "price": 1199.00,
        "stock": 16,
        "specs": "Cores: 8, Threads: 16, Boost Clock: 4.1 GHz, 3D V-Cache: 96MB L3, Socket: AM4 Upgrade King",
        "image_path": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Intel Core i3-14100 Processor",
        "category": "Processors",
        "price": 599.00,
        "stock": 24,
        "specs": "Cores: 4 Performance Cores, Threads: 8, Max Turbo: 4.7 GHz, Socket: LGA1700, UHD Graphics 730",
        "image_path": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=500&auto=format&fit=crop&q=80"
    },

    # --- GRAPHICS CARDS (GPUS) (10) ---
    {
        "name": "ASUS ROG Strix GeForce RTX 4090 OC 24GB",
        "category": "Graphics Cards",
        "price": 9999.00,
        "stock": 4,
        "specs": "VRAM: 24GB GDDR6X, Bus: 384-bit, Boost Clock: 2640 MHz, Cooler: Axial-tech 3.5-slot, DLSS 3.5 Support",
        "image_path": "https://images.unsplash.com/photo-1591488320449-011701bb6704?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI GeForce RTX 4080 SUPER 16GB Gaming X Slim",
        "category": "Graphics Cards",
        "price": 5499.00,
        "stock": 7,
        "specs": "VRAM: 16GB GDDR6X, Bus: 256-bit, Boost: 2610 MHz, TRI FROZR 3 Thermal Design, Ray Tracing Gen3",
        "image_path": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Gigabyte GeForce RTX 4070 Ti SUPER Gaming OC 16GB",
        "category": "Graphics Cards",
        "price": 4299.00,
        "stock": 11,
        "specs": "VRAM: 16GB GDDR6X, CUDA Cores: 8448, Windforce 3X Cooling, Dual BIOS, RGB Fusion",
        "image_path": "https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Sapphire Nitro+ AMD Radeon RX 7900 XTX 24GB",
        "category": "Graphics Cards",
        "price": 4999.00,
        "stock": 6,
        "specs": "VRAM: 24GB GDDR6, Bus: 384-bit, Boost Clock: 2680 MHz, Vapor-X Chamber, Dual ARGB Light Bar",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASUS TUF Gaming GeForce RTX 4070 SUPER 12GB",
        "category": "Graphics Cards",
        "price": 3399.00,
        "stock": 15,
        "specs": "VRAM: 12GB GDDR6X, Military-grade Capacitors, Dual Ball Bearings, Metal Exoskeleton",
        "image_path": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ZOTAC Gaming GeForce RTX 4070 Twin Edge 12GB",
        "category": "Graphics Cards",
        "price": 2899.00,
        "stock": 19,
        "specs": "VRAM: 12GB GDDR6X, Compact Dual-Slot Design, IceStorm 2.0 Cooling, SPECTRA RGB",
        "image_path": "https://images.unsplash.com/photo-1591488320449-011701bb6704?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "PowerColor Hellhound Radeon RX 7800 XT 16GB",
        "category": "Graphics Cards",
        "price": 2699.00,
        "stock": 14,
        "specs": "VRAM: 16GB GDDR6, 256-bit Bus, RDNA 3 Architecture, Dual LED lighting (Ice Blue/Amethyst)",
        "image_path": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI GeForce RTX 4060 VENTUS 2X Black 8GB",
        "category": "Graphics Cards",
        "price": 1499.00,
        "stock": 28,
        "specs": "VRAM: 8GB GDDR6, Bus: 128-bit, TORX Fan 4.0, Low Power Consumption (115W TDP)",
        "image_path": "https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "XFX Speedster QICK 319 Radeon RX 7700 XT 12GB",
        "category": "Graphics Cards",
        "price": 2199.00,
        "stock": 12,
        "specs": "VRAM: 12GB GDDR6, 192-bit, Triple Fan Thermal Solution, AMD Infinity Cache 48MB",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Intel Arc A770 Phantom Gaming 16GB",
        "category": "Graphics Cards",
        "price": 1599.00,
        "stock": 8,
        "specs": "VRAM: 16GB GDDR6, Bus: 256-bit, XeSS AI Upscaling, AV1 Hardware Encoding, Triple Fan Cooler",
        "image_path": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=500&auto=format&fit=crop&q=80"
    },

    # --- MOTHERBOARDS (10) ---
    {
        "name": "ASUS ROG Maximus Z790 Dark Hero",
        "category": "Motherboards",
        "price": 3199.00,
        "stock": 5,
        "specs": "Socket: LGA1700, Chipset: Intel Z790, VRM: 20+1+2 Phases, WiFi 7, PCIe 5.0 x16 & M.2, Thunderbolt 4",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI MAG B650 Tomahawk WiFi",
        "category": "Motherboards",
        "price": 1099.00,
        "stock": 25,
        "specs": "Socket: AM5, Chipset: AMD B650, VRM: 14+2+1 Duet Rail, DDR5 Boost up to 7600+ MHz, PCIe 4.0 M.2, 2.5G LAN",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Gigabyte X670E AORUS Master",
        "category": "Motherboards",
        "price": 2499.00,
        "stock": 7,
        "specs": "Socket: AM5, Chipset: AMD X670E, PCIe 5.0 Ready, 4x M.2 Gen5/Gen4, Fins-Array III Heatsink, DDR5 8000+ OC",
        "image_path": "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASUS TUF Gaming B760-PLUS WiFi",
        "category": "Motherboards",
        "price": 999.00,
        "stock": 22,
        "specs": "Socket: LGA1700, Chipset: Intel B760, 12+1 DrMOS Power Stages, PCIe 5.0, WiFi 6, Realtek 2.5Gb Ethernet",
        "image_path": "https://images.unsplash.com/photo-1563770660941-20978e870e26?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASRock B650M Pro RS WiFi",
        "category": "Motherboards",
        "price": 699.00,
        "stock": 30,
        "specs": "Form Factor: Micro-ATX, Socket: AM5, 8+2+1 Power Phase, Blazing M.2 PCIe Gen5, Dragon 2.5G LAN, WiFi 6E",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI PRO Z790-A MAX WiFi",
        "category": "Motherboards",
        "price": 1399.00,
        "stock": 16,
        "specs": "Socket: LGA1700, Chipset: Intel Z790, 16+1+1 DRPS, Lightning Gen 5 PCIe, Wi-Fi 7 Solution, Extended Heatsink",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASUS ROG Strix B650E-I Gaming WiFi",
        "category": "Motherboards",
        "price": 1599.00,
        "stock": 9,
        "specs": "Form Factor: Mini-ITX, Socket: AM5, 10+2 Power Stages, PCIe 5.0 x16, ROG Strix Hive Audio & Control Interface",
        "image_path": "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Gigabyte B760M DS3H AX",
        "category": "Motherboards",
        "price": 649.00,
        "stock": 35,
        "specs": "Form Factor: Micro-ATX, Socket: LGA1700, 6+2+1 Hybrid Phases, Dual PCIe 4.0 M.2, Onboard WiFi 6E, Q-Flash Plus",
        "image_path": "https://images.unsplash.com/photo-1563770660941-20978e870e26?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASRock Z790 Taichi Lite",
        "category": "Motherboards",
        "price": 1899.00,
        "stock": 6,
        "specs": "Socket: LGA1700, 24-Phase SPS VRM, Killer 2.5G LAN + Killer WiFi 6E, Dual Thunderbolt 4 Type-C ports",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI MPG B550 Gaming Plus",
        "category": "Motherboards",
        "price": 549.00,
        "stock": 18,
        "specs": "Socket: AM4, Chipset: AMD B550, Lightning Gen 4 M.2, Audio Boost, Core Boost, Flash BIOS Button",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },

    # --- MEMORY (RAM) (10) ---
    {
        "name": "Corsair Dominator Titanium RGB DDR5 32GB (2x16GB) 6000MHz",
        "category": "RAM",
        "price": 999.00,
        "stock": 12,
        "specs": "Capacity: 32GB (2x16GB), Speed: 6000MHz CL30, Intel XMP 3.0 & AMD EXPO, Top Bar Swappable, iCUE RGB",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "G.Skill Trident Z5 RGB DDR5 32GB (2x16GB) 6400MHz",
        "category": "RAM",
        "price": 689.00,
        "stock": 20,
        "specs": "Capacity: 32GB (2x16GB), Speed: 6400MHz CL32, Sleek Aluminum Heatspreader, Streamlined RGB Light Bar",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Kingston Fury Beast RGB DDR5 32GB (2x16GB) 6000MHz",
        "category": "RAM",
        "price": 549.00,
        "stock": 25,
        "specs": "Capacity: 32GB (2x16GB), Speed: 6000MHz CL36, AMD EXPO Certified, Infrared Sync Technology",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Corsair Vengeance DDR5 64GB (2x32GB) 5600MHz",
        "category": "RAM",
        "price": 949.00,
        "stock": 10,
        "specs": "Capacity: 64GB (2x32GB), Speed: 5600MHz CL40, Low-Profile Height (35mm), Solid Aluminum Heatspreader",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "TeamGroup T-Force Delta RGB DDR5 32GB (2x16GB) 6000MHz",
        "category": "RAM",
        "price": 529.00,
        "stock": 30,
        "specs": "Capacity: 32GB (2x16GB), Speed: 6000MHz CL30, White Heatspreader, 120 Ultra-Wide Angle RGB",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "G.Skill Ripjaws S5 DDR5 32GB (2x16GB) 5600MHz",
        "category": "RAM",
        "price": 479.00,
        "stock": 28,
        "specs": "Capacity: 32GB (2x16GB), Speed: 5600MHz CL36, Non-RGB Matte Black, Compact 33mm Height",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Corsair Vengeance LPX DDR4 16GB (2x8GB) 3200MHz",
        "category": "RAM",
        "price": 189.00,
        "stock": 45,
        "specs": "Capacity: 16GB (2x8GB), Speed: 3200MHz CL16, Pure Aluminum Heat Spreader, Intel XMP 2.0 Support",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "G.Skill Trident Z Neo DDR4 32GB (2x16GB) 3600MHz",
        "category": "RAM",
        "price": 389.00,
        "stock": 22,
        "specs": "Capacity: 32GB (2x16GB), Speed: 3600MHz CL18, Optimized for AMD Ryzen 3000/5000, Custom 10-layer PCB",
        "image_path": "https://images.unsplash.com/photo-1555680202-c86f0e12f086?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Kingston Fury Impact DDR5 SODIMM 32GB (2x16GB) 4800MHz",
        "category": "RAM",
        "price": 499.00,
        "stock": 15,
        "specs": "Laptop SODIMM, Capacity: 32GB (2x16GB), Speed: 4800MHz CL38, Plug N Play Automatic Overclocking",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Crucial Pro DDR5 32GB (2x16GB) 5600MHz",
        "category": "RAM",
        "price": 439.00,
        "stock": 35,
        "specs": "Capacity: 32GB (2x16GB), Speed: 5600MHz CL46, Universal Intel XMP 3.0 & AMD EXPO Support, Matte Black",
        "image_path": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=500&auto=format&fit=crop&q=80"
    },

    # --- STORAGE (SSDS & HDDS) (10) ---
    {
        "name": "Samsung 990 PRO 2TB NVMe M.2 SSD with Heatsink",
        "category": "Storage",
        "price": 999.00,
        "stock": 25,
        "specs": "Capacity: 2TB, Read: Up to 7450 MB/s, Write: Up to 6900 MB/s, Interface: PCIe Gen4 x4, PS5 Compatible",
        "image_path": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "WD_BLACK SN850X 1TB NVMe M.2 SSD",
        "category": "Storage",
        "price": 469.00,
        "stock": 32,
        "specs": "Capacity: 1TB, Read: 7300 MB/s, Write: 6300 MB/s, Game Mode 2.0 Predictive Loading, PCIe Gen4",
        "image_path": "https://images.unsplash.com/photo-1531492746076-161ca9bcad58?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Crucial T705 2TB PCIe Gen5 NVMe SSD",
        "category": "Storage",
        "price": 1499.00,
        "stock": 6,
        "specs": "Capacity: 2TB, Blistering Read: 14500 MB/s, Write: 12700 MB/s, Next-Gen PCIe 5.0 x4, Premium Heatsink",
        "image_path": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Kingston KC3000 2TB PCIe 4.0 NVMe SSD",
        "category": "Storage",
        "price": 729.00,
        "stock": 18,
        "specs": "Capacity: 2TB, Read: 7000 MB/s, Write: 7000 MB/s, Graphene Aluminum Heatspreader, Phison E18 Controller",
        "image_path": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Lexar NM790 4TB M.2 2280 NVMe SSD",
        "category": "Storage",
        "price": 1199.00,
        "stock": 10,
        "specs": "Massive 4TB Capacity, Read: 7400 MB/s, Write: 6500 MB/s, HMB 3.0 & SLC Dynamic Cache, PS5 Ready",
        "image_path": "https://images.unsplash.com/photo-1531492746076-161ca9bcad58?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Samsung 870 EVO 1TB 2.5\" SATA III SSD",
        "category": "Storage",
        "price": 399.00,
        "stock": 25,
        "specs": "Capacity: 1TB, Read: 560 MB/s, Write: 530 MB/s, Interface: SATA 6Gb/s, Samsung MKX Controller",
        "image_path": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Crucial P3 Plus 1TB PCIe 4.0 3D NAND NVMe",
        "category": "Storage",
        "price": 319.00,
        "stock": 40,
        "specs": "Capacity: 1TB, Read: 5000 MB/s, Write: 3600 MB/s, Micron Advanced 3D NAND, Budget High Speed",
        "image_path": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Seagate BarraCuda 2TB 3.5\" Internal HDD",
        "category": "Storage",
        "price": 249.00,
        "stock": 30,
        "specs": "Capacity: 2TB, Spindle Speed: 7200 RPM, Cache: 256MB, Interface: SATA 6Gb/s, High Reliability",
        "image_path": "https://images.unsplash.com/photo-1531492746076-161ca9bcad58?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "WD Blue 4TB 3.5\" PC Hard Drive",
        "category": "Storage",
        "price": 429.00,
        "stock": 18,
        "specs": "Capacity: 4TB, Speed: 5400 RPM, Cache: 256MB, NoTouch Ramp Load Technology, Great for Mass Storage",
        "image_path": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Samsung T7 Shield 2TB Portable SSD (IP65 Rugged)",
        "category": "Storage",
        "price": 799.00,
        "stock": 15,
        "specs": "Portable External SSD, Capacity: 2TB, Speed: 1050 MB/s, Water & Dust Resistant (IP65), USB 3.2 Gen2",
        "image_path": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=500&auto=format&fit=crop&q=80"
    },

    # --- MONITORS (10) ---
    {
        "name": "ASUS ROG Swift OLED PG27AQDM 27\" Gaming Monitor",
        "category": "Monitors",
        "price": 4299.00,
        "stock": 5,
        "specs": "Panel: 27\" QHD (2560x1440) OLED, Refresh: 240Hz, Response: 0.03ms, DCI-P3 99%, Custom Heatsink",
        "image_path": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Samsung Odyssey Neo G9 49\" Dual QHD Curved Monitor",
        "category": "Monitors",
        "price": 6499.00,
        "stock": 3,
        "specs": "Panel: 49\" 1000R Curved Dual QHD (5120x1440) Mini-LED, 240Hz, 1ms, Quantum HDR2000, CoreSync",
        "image_path": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Alienware AW3423DWF 34\" Curved QD-OLED",
        "category": "Monitors",
        "price": 4999.00,
        "stock": 4,
        "specs": "Panel: 34\" WQHD (3440x1440) QD-OLED 1800R, 165Hz, 0.1ms, AMD FreeSync Premium Pro, VESA DisplayHDR True Black 400",
        "image_path": "https://images.unsplash.com/photo-1547119957-637f8679db1e?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "LG UltraGear 27GR95QE-B 27\" OLED 240Hz",
        "category": "Monitors",
        "price": 3899.00,
        "stock": 8,
        "specs": "Panel: 27\" QHD OLED, 240Hz, 0.03ms (GtG), Anti-Glare/Low Reflection, G-SYNC Compatible, HDR10",
        "image_path": "https://images.unsplash.com/photo-1551645120-d70bfe84c826?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Dell UltraSharp U2724D 27\" IPS Black",
        "category": "Monitors",
        "price": 2399.00,
        "stock": 14,
        "specs": "Panel: 27\" QHD IPS Black Technology, 2000:1 Contrast, 120Hz, 100% sRGB & 98% DCI-P3, USB-C 90W Hub",
        "image_path": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "BenQ ZOWIE XL2546K 24.5\" 240Hz Esports Monitor",
        "category": "Monitors",
        "price": 2299.00,
        "stock": 12,
        "specs": "Panel: 24.5\" FHD Fast TN, 240Hz, DyAc+ Technology (Clear Motion), Esports Shield, S-Switch",
        "image_path": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI MAG 274QRF QD E2 27\" Rapid IPS",
        "category": "Monitors",
        "price": 1499.00,
        "stock": 20,
        "specs": "Panel: 27\" WQHD Quantum Dot Rapid IPS, 180Hz, 1ms, 98% Adobe RGB, KVM Switch, Type-C 65W PD",
        "image_path": "https://images.unsplash.com/photo-1547119957-637f8679db1e?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "AOC 24G2SP 23.8\" Gaming Monitor",
        "category": "Monitors",
        "price": 599.00,
        "stock": 35,
        "specs": "Panel: 23.8\" Full HD IPS, 165Hz, 1ms MPRT, FreeSync Premium, Height-Adjustable Stand, HDR Mode",
        "image_path": "https://images.unsplash.com/photo-1551645120-d70bfe84c826?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Gigabyte M32U 31.5\" 4K 144Hz Gaming Monitor",
        "category": "Monitors",
        "price": 2999.00,
        "stock": 9,
        "specs": "Panel: 31.5\" SS IPS 4K (3840x2160), 144Hz (120Hz for Console), HDMI 2.1, KVM Switch, VESA DisplayHDR400",
        "image_path": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Apple Studio Display 27\" 5K Retina",
        "category": "Monitors",
        "price": 6999.00,
        "stock": 4,
        "specs": "Panel: 27\" 5K (5120x2880) Retina, 600 nits, P3 Wide Color, 12MP Ultra-Wide Camera with Center Stage, 6-Speaker System",
        "image_path": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&auto=format&fit=crop&q=80"
    },

    # --- POWER SUPPLIES (PSU) (10) ---
    {
        "name": "Corsair RM1000e (2023) Fully Modular 1000W 80+ Gold",
        "category": "Power Supplies",
        "price": 799.00,
        "stock": 16,
        "specs": "Wattage: 1000W, Efficiency: 80 PLUS Gold & Cybenetics Platinum, ATX 3.0 & PCIe 5.0 12VHPWR Cable Included, Zero RPM Mode",
        "image_path": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Seasonic FOCUS GX-850 850W 80+ Gold Fully Modular",
        "category": "Power Supplies",
        "price": 689.00,
        "stock": 20,
        "specs": "Wattage: 850W, Efficiency: 80 PLUS Gold, Japanese 105C Capacitors, Fluid Dynamic Bearing Fan, 10-Year Warranty",
        "image_path": "https://images.unsplash.com/photo-1591488320449-011701bb6704?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "MSI MAG A850GL PCIE5 850W 80+ Gold",
        "category": "Power Supplies",
        "price": 579.00,
        "stock": 22,
        "specs": "Wattage: 850W, ATX 3.0 Compatible, Native 16-pin PCIe 5.0 Connector with Dual-Color Safety Design, Compact 140mm Size",
        "image_path": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "be quiet! Dark Power Pro 13 1300W Titanium",
        "category": "Power Supplies",
        "price": 1899.00,
        "stock": 4,
        "specs": "Wattage: 1300W, Efficiency: 80 PLUS Titanium (up to 94.4%), Full Digital Control, Frameless Silent Wings Fan, Overclocking Key",
        "image_path": "https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Corsair SF750 750W 80+ Platinum SFX Modular",
        "category": "Power Supplies",
        "price": 749.00,
        "stock": 10,
        "specs": "Small Form Factor (SFX), Wattage: 750W, 80 PLUS Platinum, Individually Sleeved Cables, 92mm PWM Fan with Zero RPM",
        "image_path": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Thermalright TR-TG750 750W 80+ Gold",
        "category": "Power Supplies",
        "price": 389.00,
        "stock": 25,
        "specs": "Wattage: 750W, 80 PLUS Gold Certified, PCIe 5.0 Ready, Active PFC, 120mm Hydraulic Bearing Silent Fan",
        "image_path": "https://images.unsplash.com/photo-1591488320449-011701bb6704?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASUS ROG Thor 1200W Platinum II",
        "category": "Power Supplies",
        "price": 1799.00,
        "stock": 5,
        "specs": "Wattage: 1200W, 80 PLUS Platinum, OLED Power Display for Real-time Wattage, ROG Heatsinks, 16-pin PCIe Cable",
        "image_path": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Cooler Master MWE Gold 650 V2 Full Modular",
        "category": "Power Supplies",
        "price": 399.00,
        "stock": 30,
        "specs": "Wattage: 650W, 80 PLUS Gold, Flat Black Cables, 120mm HDB Fan, 5-Year Manufacturer Warranty",
        "image_path": "https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "FSP Hydro PTM PRO 1200W ATX3.0 PCIe5.0",
        "category": "Power Supplies",
        "price": 1199.00,
        "stock": 7,
        "specs": "Wattage: 1200W, 80 PLUS Platinum, Conformal Coating (Anti-dust, Humidity & Stain), Eco Semi-fanless Switch",
        "image_path": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Deepcool PK550D 550W 80+ Bronze",
        "category": "Power Supplies",
        "price": 219.00,
        "stock": 40,
        "specs": "Wattage: 550W, 80 PLUS Bronze Certified, Direct Output Flat Cables, Highly Reliable Budget Power Supply",
        "image_path": "https://images.unsplash.com/photo-1591488320449-011701bb6704?w=500&auto=format&fit=crop&q=80"
    },

    # --- PC CASES (10) ---
    {
        "name": "Lian Li O11 Dynamic EVO RGB Black",
        "category": "PC Cases",
        "price": 799.00,
        "stock": 14,
        "specs": "Type: Dual Chamber Mid-Tower, Support: E-ATX, Dual 420mm Radiators, Reversible Chassis, Wrap-around ARGB Strip",
        "image_path": "https://images.unsplash.com/photo-1587202372634-32705e3bf49c?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "NZXT H9 Flow Dual-Chamber Mid-Tower Case",
        "category": "PC Cases",
        "price": 729.00,
        "stock": 11,
        "specs": "Type: Mid-Tower, Seamless Glass Front & Side Panels, Support up to 10 Fans / 360mm Rad, Perforated Top & Side Panels",
        "image_path": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Fractal Design North Charcoal Black (Walnut Front)",
        "category": "PC Cases",
        "price": 699.00,
        "stock": 9,
        "specs": "Type: Mid-Tower, Real FSC-Certified Walnut Slats Front, Mesh or Tempered Glass, 2x Aspect 140mm PWM Fans Included",
        "image_path": "https://images.unsplash.com/photo-1550745165-9bc0b252726f?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Corsair 4000D Airflow Tempered Glass",
        "category": "PC Cases",
        "price": 429.00,
        "stock": 25,
        "specs": "Type: ATX Mid-Tower, High-Airflow Front Panel, RapidRoute Cable Management, 2x 120mm AirGuide Fans, Black/White",
        "image_path": "https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Montech KING 95 PRO Curved Glass Panoramic Case",
        "category": "PC Cases",
        "price": 589.00,
        "stock": 15,
        "specs": "Type: Dual Chamber ATX, Curved Tempered Glass, Included 6x ARGB PWM Fans, Swappable Mesh Front Panel, RGB Controller",
        "image_path": "https://images.unsplash.com/photo-1587202372634-32705e3bf49c?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Phanteks NV5 Panoramic Glass Mid-Tower",
        "category": "PC Cases",
        "price": 499.00,
        "stock": 12,
        "specs": "Type: Mid-Tower, Seamless Glass View, Support for 8x 120mm Fans, Integrated D-RGB Cover, GPU Support Bracket Included",
        "image_path": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Cooler Master MasterBox Q300L Micro-ATX",
        "category": "PC Cases",
        "price": 199.00,
        "stock": 35,
        "specs": "Type: Micro-ATX Mini Tower, Patterned Magnetic Dust Filters, Clean Edge-to-Edge Acrylic Panel, Vertical/Horizontal Placement",
        "image_path": "https://images.unsplash.com/photo-1550745165-9bc0b252726f?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Lian Li A4-H2O Mini-ITX Small Form Factor",
        "category": "PC Cases",
        "price": 649.00,
        "stock": 7,
        "specs": "Volume: 11 Liters SFF, Sandwich Layout with PCIe 4.0 Riser Cable, Supports Triple-Slot 322mm GPU & 240mm AIO Cooler",
        "image_path": "https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Deepcool CH560 DIGITAL High Airflow Mid-Tower",
        "category": "PC Cases",
        "price": 449.00,
        "stock": 18,
        "specs": "Type: ATX Mid-Tower, Built-in Dual-Status Digital Display (CPU/GPU Temp & Usage), 3x 140mm ARGB Fans + 1x 120mm ARGB Fan",
        "image_path": "https://images.unsplash.com/photo-1587202372634-32705e3bf49c?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "HYTE Y60 Panoramic Aesthetic Case",
        "category": "PC Cases",
        "price": 899.00,
        "stock": 6,
        "specs": "Type: 3-Piece Panoramic Glass Mid-Tower, Integrated Luxury PCIe 4.0 Vertical GPU Riser, Cold Floor Cooling System",
        "image_path": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=500&auto=format&fit=crop&q=80"
    },

    # --- KEYBOARDS (8) ---
    {
        "name": "Keychron Q1 Pro Wireless Custom Mechanical Keyboard",
        "category": "Keyboards",
        "price": 899.00,
        "stock": 12,
        "specs": "Layout: 75%, Full CNC Aluminum Body, Double-Gasket Mount, Hot-Swappable, QMK/VIA Programmable, Bluetooth 5.1 & Wired",
        "image_path": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Wooting 60HE+ Analog Hall Effect Gaming Keyboard",
        "category": "Keyboards",
        "price": 1099.00,
        "stock": 8,
        "specs": "Switches: Lekker Linear (Hall Effect), Rapid Trigger (0.1mm actuation), 0.1-4.0mm Adjustable Actuation, 60% Layout",
        "image_path": "https://images.unsplash.com/photo-1618384887929-16ec33fab9ef?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ASUS ROG Azoth 75% Wireless Custom Gaming Keyboard",
        "category": "Keyboards",
        "price": 1199.00,
        "stock": 7,
        "specs": "Switches: ROG NX Pre-lubed Mechanical, 2\" OLED Display & 3-way Knob, Silicone Gasket Mount, Lube Kit Included",
        "image_path": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Razer Huntsman V3 Pro Tenkeyless",
        "category": "Keyboards",
        "price": 999.00,
        "stock": 10,
        "specs": "Switches: Gen-2 Analog Optical, Rapid Trigger Mode, Multi-function Digital Dial & 3 Dedicated Control Buttons",
        "image_path": "https://images.unsplash.com/photo-1618384887929-16ec33fab9ef?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Logitech G PRO X TKL LIGHTSPEED",
        "category": "Keyboards",
        "price": 799.00,
        "stock": 18,
        "specs": "Switches: GX Brown Tactile, LIGHTSPEED Wireless & Bluetooth, Dual-shot PBT Keycaps, Media Controls & Volume Roller",
        "image_path": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Epomaker Galaxy80 Aluminum Gasket Mechanical Keyboard",
        "category": "Keyboards",
        "price": 469.00,
        "stock": 20,
        "specs": "Layout: TKL (80%), Solid Aluminum Alloy Case, 5-layer Sound Dampening, Hot-swappable Tri-Mode Wireless, RGB Lightbar",
        "image_path": "https://images.unsplash.com/photo-1618384887929-16ec33fab9ef?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Redragon K552 Kumara RGB Mechanical",
        "category": "Keyboards",
        "price": 159.00,
        "stock": 50,
        "specs": "Layout: 87 Keys Compact, Outemu Red Linear Switches, Rainbow RGB Backlight, Metal & ABS Construction, Budget Beast",
        "image_path": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Ducky One 3 Daybreak Mechanical Keyboard",
        "category": "Keyboards",
        "price": 599.00,
        "stock": 14,
        "specs": "Switches: Cherry MX Speed Silver, QUACK Mechanics Sound Optimization, True PBT Seamless Keycaps, Hot-swappable Kailh Sockets",
        "image_path": "https://images.unsplash.com/photo-1618384887929-16ec33fab9ef?w=500&auto=format&fit=crop&q=80"
    },

    # --- MICE (8) ---
    {
        "name": "Logitech G PRO X SUPERLIGHT 2 Wireless",
        "category": "Mice",
        "price": 689.00,
        "stock": 25,
        "specs": "Weight: 60g Ultra-lightweight, Sensor: HERO 2 32000 DPI, LIGHTFORCE Hybrid Switches, 4K Polling Rate, 95h Battery",
        "image_path": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Razer DeathAdder V3 Pro Wireless Ergonomic",
        "category": "Mice",
        "price": 649.00,
        "stock": 20,
        "specs": "Weight: 63g, Sensor: Focus Pro 30K Optical, Gen-3 Optical Mouse Switches, 90h Battery, Iconic Ergonomic Form Factor",
        "image_path": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Razer Viper V3 Pro Ultra-lightweight 8000Hz",
        "category": "Mice",
        "price": 759.00,
        "stock": 14,
        "specs": "Weight: 54g, True 8000Hz Wireless Polling Rate, Focus Pro 35K Gen-2 Sensor, 95h Battery, Esports Symmetrical Shape",
        "image_path": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Logitech MX Master 3S Wireless Performance Mouse",
        "category": "Mice",
        "price": 469.00,
        "stock": 30,
        "specs": "Sensor: Darkfield 8000 DPI (Works on Glass), Quiet Clicks (90% noise reduction), MagSpeed Electromagnetic Scroll, USB-C",
        "image_path": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Scyrox V8 Wireless 8K Gaming Mouse",
        "category": "Mice",
        "price": 329.00,
        "stock": 22,
        "specs": "Weight: 36g Featherweight, PixArt PAW3950 Sensor, 8000Hz Polling Dongle Included, Omron Optical Switches",
        "image_path": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Pulsar X2V2 Wireless Gaming Mouse",
        "category": "Mice",
        "price": 429.00,
        "stock": 16,
        "specs": "Weight: 53g, Sensor: PAW3395 26K DPI, Optical Switches, Pulsar Blue Encoder, Symmetrical Symmetrical Claw Grip",
        "image_path": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "ZOWIE EC2-CW Wireless Esports Mouse",
        "category": "Mice",
        "price": 629.00,
        "stock": 12,
        "specs": "Enhanced Wireless Receiver with Charging Station, 3370 Sensor, 24-step Scroll Wheel, Driverless Plug-and-Play",
        "image_path": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Logitech G502 X PLUS Wireless RGB",
        "category": "Mice",
        "price": 619.00,
        "stock": 15,
        "specs": "HERO 25K Sensor, LIGHTFORCE Hybrid Optical-Mechanical Switches, 13 Programmable Controls, 8-zone Active RGB",
        "image_path": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&auto=format&fit=crop&q=80"
    },

    # --- HEADPHONES / HEADSETS (8) ---
    {
        "name": "SteelSeries Arctis Nova Pro Wireless",
        "category": "Headphones",
        "price": 1699.00,
        "stock": 9,
        "specs": "Audio: Premium High Fidelity Drivers with 360 Spatial Audio, Active Noise Cancellation (ANC), Dual USB Infinity DAC, Hot-swap Battery",
        "image_path": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "HyperX Cloud III Wireless Gaming Headset",
        "category": "Headphones",
        "price": 649.00,
        "stock": 25,
        "specs": "Battery: Up to 120 Hours, Drivers: Angled 53mm, DTS Headphone:X Spatial Audio, Ultra-clear 10mm Noise-Cancelling Mic",
        "image_path": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Sony WH-1000XM5 Wireless Noise-Cancelling Headphones",
        "category": "Headphones",
        "price": 1499.00,
        "stock": 15,
        "specs": "Industry-leading ANC with 8 Microphones, Integrated Processor V1, LDAC High-Res Audio, 30h Battery, Lightweight Design",
        "image_path": "https://images.unsplash.com/photo-1583394838336-acd977736f90?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Logitech G PRO X 2 LIGHTSPEED Wireless",
        "category": "Headphones",
        "price": 1099.00,
        "stock": 14,
        "specs": "Drivers: 50mm PRO-G Graphene Drivers, LIGHTSPEED Wireless, Bluetooth & 3.5mm Aux, Up to 50h Battery, Blue VO!CE Filters",
        "image_path": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Audio-Technica ATH-M50x Professional Studio Monitor",
        "category": "Headphones",
        "price": 699.00,
        "stock": 20,
        "specs": "Drivers: 45mm Large-aperture Drivers with Copper-clad Aluminum Wire Voice Coils, 90 Swiveling Earcups, Detachable Cables",
        "image_path": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Razer BlackShark V2 HyperSpeed Wireless",
        "category": "Headphones",
        "price": 569.00,
        "stock": 22,
        "specs": "Weight: 280g Ultra-light, Drivers: TriForce Titanium 50mm, HyperClear Super Wideband Mic, THX Spatial Audio, 70h Battery",
        "image_path": "https://images.unsplash.com/photo-1583394838336-acd977736f90?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Sennheiser HD 560S Audiophile Open-Back Headphones",
        "category": "Headphones",
        "price": 899.00,
        "stock": 12,
        "specs": "Acoustic: Open-back Transducer, Frequency: 6Hz - 38kHz, Angled E.A.R. Driver Placement, Exceptional Soundstage and Imaging",
        "image_path": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&auto=format&fit=crop&q=80"
    },
    {
        "name": "Beyerdynamic DT 770 PRO 80 Ohm Studio Headphones",
        "category": "Headphones",
        "price": 799.00,
        "stock": 16,
        "specs": "Type: Closed Reference Studio Headphones, Impedance: 80 Ohm, Bass Reflex System, Soft Velour Replaceable Earpads, Made in Germany",
        "image_path": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=500&auto=format&fit=crop&q=80"
    }
]

# Write SQL file
with open("populate_products.sql", "w", encoding="utf-8") as f:
    f.write("-- Computer Hardware Store 100+ Product Seeder Script\n")
    f.write("-- Inserts or updates products with real-world specifications and web image links\n\n")
    f.write("BEGIN;\n\n")
    for p in products:
        name_esc = p["name"].replace("'", "''")
        cat_esc = p["category"].replace("'", "''")
        specs_esc = p["specs"].replace("'", "''")
        img_esc = p["image_path"].replace("'", "''")
        price = p["price"]
        stock = p["stock"]

        sql = (
            f"INSERT INTO products (name, category, price, stock, specs, image_path) "
            f"VALUES ('{name_esc}', '{cat_esc}', {price:.2f}, {stock}, '{specs_esc}', '{img_esc}') "
            f"ON CONFLICT (name) DO UPDATE SET "
            f"category = EXCLUDED.category, price = EXCLUDED.price, stock = EXCLUDED.stock, "
            f"specs = EXCLUDED.specs, image_path = EXCLUDED.image_path;\n"
        )
        f.write(sql)
    f.write("\nCOMMIT;\n")

print(f"Successfully generated populate_products.sql with {len(products)} products.")
