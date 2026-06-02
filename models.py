from storage import Storage


VALID_CROP_TYPES = ['蔬菜', '水果', '花卉', '药材', '其他']
VALID_QUALITIES = ['优', '良', '中', '差']


class GreenhouseManager:
    def __init__(self):
        self.storage = Storage()

    def add_crop(self, name, variety, area, plant_date, crop_type):
        if crop_type not in VALID_CROP_TYPES:
            raise ValueError(f'作物类型必须是: {", ".join(VALID_CROP_TYPES)}')
        if not name or not variety or not area or not plant_date:
            raise ValueError('作物名称、品种、面积、种植日期不能为空')
        
        crop_data = {
            'variety': variety,
            'area': area,
            'plant_date': plant_date,
            'type': crop_type,
            'env_records': [],
            'harvest_records': []
        }
        self.storage.add_crop(name, crop_data)
        return f'作物 {name} 添加成功'

    def add_env_record(self, crop_name, date, temp, humidity, light):
        if not date:
            raise ValueError('记录日期不能为空')
        temp = float(temp)
        humidity = float(humidity)
        if not light:
            raise ValueError('光照强度不能为空')
        
        crop = self.storage.get_crop(crop_name)
        if not crop:
            raise ValueError(f'作物 {crop_name} 不存在')
        
        env_record = {
            'date': date,
            'temp': float(temp),
            'humidity': float(humidity),
            'light': light
        }
        crop['env_records'].append(env_record)
        self.storage.update_crop(crop_name, crop)
        return f'{crop_name} 环境参数记录成功'

    def add_harvest_record(self, crop_name, date, weight_kg, quality):
        if quality not in VALID_QUALITIES:
            raise ValueError(f'收获质量必须是: {", ".join(VALID_QUALITIES)}')
        weight_kg = float(weight_kg)
        if weight_kg <= 0:
            raise ValueError('收获重量必须为正数')
        if not date:
            raise ValueError('收获日期不能为空')
        
        crop = self.storage.get_crop(crop_name)
        if not crop:
            raise ValueError(f'作物 {crop_name} 不存在')
        
        harvest_record = {
            'date': date,
            'weight_kg': float(weight_kg),
            'quality': quality
        }
        crop['harvest_records'].append(harvest_record)
        self.storage.update_crop(crop_name, crop)
        return f'{crop_name} 收获记录成功'

    def check_alert(self, crop_name):
        crop = self.storage.get_crop(crop_name)
        if not crop:
            raise ValueError(f'作物 {crop_name} 不存在')
        
        if not crop['env_records']:
            return f'该作物暂无环境记录'
        
        latest = crop['env_records'][-1]
        alerts = []
        
        if latest['temp'] > 35:
            alerts.append(f'温度过高: {latest["temp"]}°C (超过35°C)')
        elif latest['temp'] < 10:
            alerts.append(f'温度过低: {latest["temp"]}°C (低于10°C)')
        
        if latest['humidity'] > 90:
            alerts.append(f'湿度过高: {latest["humidity"]}% (超过90%)')
        elif latest['humidity'] < 40:
            alerts.append(f'湿度过低: {latest["humidity"]}% (低于40%)')
        
        if alerts:
            return f'【警告】{crop_name} 发现异常:\n' + '\n'.join(alerts)
        else:
            return f'{crop_name} 环境参数正常'

    def get_monthly_harvest(self, month):
        all_crops = self.storage.get_all_crops()
        summary = {}
        
        for crop_name, crop_data in all_crops.items():
            total_weight = 0
            for record in crop_data['harvest_records']:
                if record['date'].startswith(month):
                    total_weight += record['weight_kg']
            if total_weight > 0:
                summary[crop_name] = total_weight
        
        if not summary:
            return f'{month} 月没有收获记录'
        
        result = [f'{month} 月各作物收获量汇总:']
        for crop_name, weight in summary.items():
            result.append(f'  {crop_name}: {weight} kg')
        return '\n'.join(result)
