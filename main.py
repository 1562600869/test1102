import argparse
import sys
from models import GreenhouseManager, VALID_CROP_TYPES, VALID_QUALITIES


def main():
    parser = argparse.ArgumentParser(description='温室大棚种植管理系统')
    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    add_crop_parser = subparsers.add_parser('add-crop', help='添加作物')
    add_crop_parser.add_argument('name', help='作物名称')
    add_crop_parser.add_argument('--variety', required=True, help='品种')
    add_crop_parser.add_argument('--area', required=True, help='种植面积')
    add_crop_parser.add_argument('--plant-date', required=True, help='种植日期 (YYYY-MM-DD)')
    add_crop_parser.add_argument('--type', required=True, 
                                 choices=VALID_CROP_TYPES,
                                 help=f'作物类型: {", ".join(VALID_CROP_TYPES)}')

    env_parser = subparsers.add_parser('env', help='记录环境参数')
    env_parser.add_argument('crop_name', help='作物名称')
    env_parser.add_argument('--date', required=True, help='记录日期 (YYYY-MM-DD)')
    env_parser.add_argument('--temp', required=True, type=float, help='温度 (°C)')
    env_parser.add_argument('--humidity', required=True, type=float, help='湿度 (%%)')
    env_parser.add_argument('--light', required=True, help='光照强度')

    harvest_parser = subparsers.add_parser('harvest', help='记录收获')
    harvest_parser.add_argument('crop_name', help='作物名称')
    harvest_parser.add_argument('--date', required=True, help='收获日期 (YYYY-MM-DD)')
    harvest_parser.add_argument('--weight-kg', required=True, type=float, help='收获重量 (kg)')
    harvest_parser.add_argument('--quality', required=True, 
                                choices=VALID_QUALITIES,
                                help=f'收获质量: {", ".join(VALID_QUALITIES)}')

    alert_parser = subparsers.add_parser('alert', help='检查环境异常')
    alert_parser.add_argument('crop_name', help='作物名称')

    monthly_parser = subparsers.add_parser('monthly-harvest', help='某月收获量汇总')
    monthly_parser.add_argument('--month', required=True, help='月份 (YYYY-MM)')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    manager = GreenhouseManager()

    try:
        if args.command == 'add-crop':
            result = manager.add_crop(
                args.name,
                args.variety,
                args.area,
                args.plant_date,
                args.type
            )
            print(result)

        elif args.command == 'env':
            result = manager.add_env_record(
                args.crop_name,
                args.date,
                args.temp,
                args.humidity,
                args.light
            )
            print(result)

        elif args.command == 'harvest':
            result = manager.add_harvest_record(
                args.crop_name,
                args.date,
                args.weight_kg,
                args.quality
            )
            print(result)

        elif args.command == 'alert':
            result = manager.check_alert(args.crop_name)
            print(result)

        elif args.command == 'monthly-harvest':
            result = manager.get_monthly_harvest(args.month)
            print(result)

    except ValueError as e:
        print(f'错误: {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
