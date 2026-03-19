import asyncio
import logging
import sys
import os

# 프로젝트 루트를 path에 추가하여 app 모듈에 접근 가능하게 함
sys.path.append(os.getcwd())

from app.db.session import get_async_session
from app.services.x_report_service import create_x_report

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    store_source_id = "717145476"  # 101호
    snapshot_version = "v1"
    prompt_id = "default"
    
    logger.info(f"Starting X-Report regeneration for store {store_source_id}...")
    
    async with get_async_session() as session:
        try:
            result = await create_x_report(
                session=session,
                store_source_id=store_source_id,
                store_name=None,
                snapshot_version=snapshot_version,
                prompt_id=prompt_id,
                force_regenerate=True
            )
            
            report = result["report"]
            cached = result["cached"]
            
            logger.info(f"Success! Report ID: {report.id}")
            logger.info(f"Cached: {cached}")
            
            # config_json 내용 확인
            config = report.config_json or {}
            radar = config.get("radar_data")
            keywords = config.get("keywords")
            
            if radar and keywords:
                logger.info("Verfication Passed: radar_data and keywords are now present.")
                logger.info(f"Radar Axis Count: {len(radar)}")
                logger.info(f"Keywords Count: {len(keywords)}")
            else:
                logger.warning("Verification Warning: Data might still be missing in config_json.")
                
        except Exception as e:
            logger.error(f"Failed to regenerate report: {e}")
            sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
