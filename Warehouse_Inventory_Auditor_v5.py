data = """Hammer,ZoneA,100,50
Drill,ZoneB,20,10
Saw,ZoneA,30,15
Nails,ZoneC,200,300
Screws,ZoneB,10,10
Corrupt,Line,Error
Paint,ZoneC,40,5"""

with open("warehouse_stock.txt", "w") as file:
    file.write(data)

def audit_inventory(filename):
    with open("warehouse_stock.txt", 'r') as filename:
        dictinory = {}
        listim = []
        for line in filename:
            try:
                product,zone,shelfQty,backroomQty = line.split(',')
                total_stock = int(shelfQty) + int(backroomQty)
                if zone in dictinory:
                    dictinory[zone] += total_stock
                else:
                    dictinory[zone] = total_stock
                if total_stock < 50:
                    listim.append(f"{product} ({total_stock} items)")
            except ValueError:
                continue
        return dictinory, listim

def generate_reorder_list(zone_totals, low_stock_items):
    with open("inventory_report.txt", "w") as file:
        file.write("ZONE INVENTORY COUNTS\n")
        file.write("---------------------\n")
        for zone, total_stock in zone_totals.items():
            file.write(f"{zone}: {total_stock}\n")
        file.write("\n")
        file.write("REORDER ALERTS (< 50 items)\n")
        file.write("---------------------------\n")
        for stock in low_stock_items:
            file.write(f"{stock}\n")
zone_totals, reorder_alerts = audit_inventory("warehouse_stock.txt")
generate_reorder_list(zone_totals, reorder_alerts)


