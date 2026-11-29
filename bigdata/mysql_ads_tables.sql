DROP TABLE IF EXISTS ads_traffic_stats_by_channel;
CREATE TABLE ads_traffic_stats_by_channel
(
    `dt`               VARCHAR(255) COMMENT '统计日期',
    `recent_days`      BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `channel`          VARCHAR(255) COMMENT '渠道',
    `uv_count`         BIGINT COMMENT '访客人数',
    `avg_duration_sec` BIGINT COMMENT '会话平均停留时长，单位为秒',
    `avg_page_count`   BIGINT COMMENT '会话平均浏览页面数',
    `sv_count`         BIGINT COMMENT '会话数',
    `bounce_rate`      DECIMAL(16, 2) COMMENT '跳出率'
) COMMENT '各渠道流量统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_page_path;
CREATE TABLE ads_page_path
(
    `dt`          VARCHAR(255) COMMENT '统计日期',
    `recent_days` BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `source`      VARCHAR(255) COMMENT '跳转起始页面ID',
    `target`      VARCHAR(255) COMMENT '跳转终到页面ID',
    `path_count`  BIGINT COMMENT '跳转次数'
) COMMENT '页面浏览路径分析'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_user_change;
CREATE TABLE ads_user_change
(
    `dt`               VARCHAR(255) COMMENT '统计日期',
    `user_churn_count` BIGINT COMMENT '流失用户数',
    `user_back_count`  BIGINT COMMENT '回流用户数'
) COMMENT '用户变动统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_user_retention;
CREATE TABLE ads_user_retention
(
    `dt`              VARCHAR(255) COMMENT '统计日期',
    `create_date`     VARCHAR(255) COMMENT '用户新增日期',
    `retention_day`   INT COMMENT '截至当前日期留存天数',
    `retention_count` BIGINT COMMENT '留存用户数量',
    `new_user_count`  BIGINT COMMENT '新增用户数量',
    `retention_rate`  DECIMAL(16, 2) COMMENT '留存率'
) COMMENT '用户留存率'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_user_stats;
CREATE TABLE ads_user_stats
(
    `dt`                VARCHAR(255) COMMENT '统计日期',
    `recent_days`       BIGINT COMMENT '最近n日,1:最近1日,7:最近7日,30:最近30日',
    `new_user_count`    BIGINT COMMENT '新增用户数',
    `active_user_count` BIGINT COMMENT '活跃用户数'
) COMMENT '用户新增活跃统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_user_action;
CREATE TABLE ads_user_action
(
    `dt`                VARCHAR(255) COMMENT '统计日期',
    `recent_days`       BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `home_count`        BIGINT COMMENT '浏览首页人数',
    `good_detail_count` BIGINT COMMENT '浏览商品详情页人数',
    `cart_count`        BIGINT COMMENT '加入购物车人数',
    `order_count`       BIGINT COMMENT '下单人数',
    `payment_count`     BIGINT COMMENT '支付人数'
) COMMENT '漏斗分析'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_new_buyer_stats;
CREATE TABLE ads_new_buyer_stats
(
    `dt`                     VARCHAR(255) COMMENT '统计日期',
    `recent_days`            BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `new_order_user_count`   BIGINT COMMENT '新增下单人数',
    `new_payment_user_count` BIGINT COMMENT '新增支付人数'
) COMMENT '新增交易用户统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_repeat_purchase_by_tm;
CREATE TABLE ads_repeat_purchase_by_tm
(
    `dt`                VARCHAR(255) COMMENT '统计日期',
    `recent_days`       BIGINT COMMENT '最近天数,7:最近7天,30:最近30天',
    `tm_id`             VARCHAR(255) COMMENT '品牌ID',
    `tm_name`           VARCHAR(255) COMMENT '品牌名称',
    `order_repeat_rate` DECIMAL(16, 2) COMMENT '复购率'
) COMMENT '各品牌复购率统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_stats_by_tm;
CREATE TABLE ads_trade_stats_by_tm
(
    `dt`                      VARCHAR(255) COMMENT '统计日期',
    `recent_days`             BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `tm_id`                   VARCHAR(255) COMMENT '品牌ID',
    `tm_name`                 VARCHAR(255) COMMENT '品牌名称',
    `order_count`             BIGINT COMMENT '订单数',
    `order_user_count`        BIGINT COMMENT '订单人数',
    `order_refund_count`      BIGINT COMMENT '退单数',
    `order_refund_user_count` BIGINT COMMENT '退单人数'
) COMMENT '各品牌商品交易统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_stats_by_cate;
CREATE TABLE ads_trade_stats_by_cate
(
    `dt`                      VARCHAR(255) COMMENT '统计日期',
    `recent_days`             BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `category1_id`            VARCHAR(255) COMMENT '一级分类id',
    `category1_name`          VARCHAR(255) COMMENT '一级分类名称',
    `category2_id`            VARCHAR(255) COMMENT '二级分类id',
    `category2_name`          VARCHAR(255) COMMENT '二级分类名称',
    `category3_id`            VARCHAR(255) COMMENT '三级分类id',
    `category3_name`          VARCHAR(255) COMMENT '三级分类名称',
    `order_count`             BIGINT COMMENT '订单数',
    `order_user_count`        BIGINT COMMENT '订单人数',
    `order_refund_count`      BIGINT COMMENT '退单数',
    `order_refund_user_count` BIGINT COMMENT '退单人数'
) COMMENT '各分类商品交易统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_sku_cart_num_top3_by_cate;
CREATE TABLE ads_sku_cart_num_top3_by_cate
(
    `dt`             VARCHAR(255) COMMENT '统计日期',
    `category1_id`   VARCHAR(255) COMMENT '一级分类ID',
    `category1_name` VARCHAR(255) COMMENT '一级分类名称',
    `category2_id`   VARCHAR(255) COMMENT '二级分类ID',
    `category2_name` VARCHAR(255) COMMENT '二级分类名称',
    `category3_id`   VARCHAR(255) COMMENT '三级分类ID',
    `category3_name` VARCHAR(255) COMMENT '三级分类名称',
    `sku_id`         VARCHAR(255) COMMENT '商品id',
    `sku_name`       VARCHAR(255) COMMENT '商品名称',
    `cart_num`       BIGINT COMMENT '购物车中商品数量',
    `rk`             BIGINT COMMENT '排名'
) COMMENT '各分类商品购物车存量Top10'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_stats;
CREATE TABLE ads_trade_stats
(
    `dt`                      VARCHAR(255) COMMENT '统计日期',
    `recent_days`             BIGINT COMMENT '最近天数,1:最近1日,7:最近7天,30:最近30天',
    `order_total_amount`      DECIMAL(16, 2) COMMENT '订单总额,GMV',
    `order_count`             BIGINT COMMENT '订单数',
    `order_user_count`        BIGINT COMMENT '下单人数',
    `order_refund_count`      BIGINT COMMENT '退单数',
    `order_refund_user_count` BIGINT COMMENT '退单人数'
) COMMENT '交易统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_order_by_province;
CREATE TABLE ads_order_by_province
(
    `dt`                 VARCHAR(255) COMMENT '统计日期',
    `recent_days`        BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `province_id`        VARCHAR(255) COMMENT '省份ID',
    `province_name`      VARCHAR(255) COMMENT '省份名称',
    `area_code`          VARCHAR(255) COMMENT '地区编码',
    `iso_code`           VARCHAR(255) COMMENT '国际标准地区编码',
    `iso_code_3166_2`    VARCHAR(255) COMMENT '国际标准地区编码',
    `order_count`        BIGINT COMMENT '订单数',
    `order_total_amount` DECIMAL(16, 2) COMMENT '订单金额'
) COMMENT '各地区订单统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_coupon_stats;
CREATE TABLE ads_coupon_stats
(
    `dt`          VARCHAR(255) COMMENT '统计日期',
    `coupon_id`   VARCHAR(255) COMMENT '优惠券ID',
    `coupon_name` VARCHAR(255) COMMENT '优惠券名称',
    `start_date`  VARCHAR(255) COMMENT '发布日期',
    `rule_name`   VARCHAR(255) COMMENT '优惠规则，例如满100元减10元',
    `reduce_rate` DECIMAL(16, 2) COMMENT '补贴率'
) COMMENT '优惠券统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_activity_stats;
CREATE TABLE ads_activity_stats
(
    `dt`            VARCHAR(255) COMMENT '统计日期',
    `activity_id`   VARCHAR(255) COMMENT '活动ID',
    `activity_name` VARCHAR(255) COMMENT '活动名称',
    `start_date`    VARCHAR(255) COMMENT '活动开始日期',
    `reduce_rate`   DECIMAL(16, 2) COMMENT '补贴率'
) COMMENT '活动统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_discount_amount_by_province;
CREATE TABLE ads_discount_amount_by_province
(
    `dt`                         VARCHAR(255) COMMENT '统计日期',
    `province_id`                VARCHAR(255) COMMENT '省份ID',
    `province_name`              VARCHAR(255) COMMENT '省份名称',
    `area_code`                  VARCHAR(255) COMMENT '地区编码',
    `iso_code`                   VARCHAR(255) COMMENT '国际标准地区编码',
    `iso_code_3166_2`            VARCHAR(255) COMMENT '国际标准地区编码',
    `activity_reduce_amount_7d`  DECIMAL(16, 2) COMMENT '最近7日下单活动优惠金额',
    `coupon_reduce_amount_7d`    DECIMAL(16, 2) COMMENT '最近7日下单优惠券优惠金额',
    `order_total_amount_7d`      DECIMAL(16, 2) COMMENT '最近7日下单最终金额',
    `activity_reduce_amount_30d` DECIMAL(16, 2) COMMENT '最近30日下单活动优惠金额',
    `coupon_reduce_amount_30d`   DECIMAL(16, 2) COMMENT '最近30日下单优惠券优惠金额',
    `order_total_amount_30d`     DECIMAL(16, 2) COMMENT '最近30日下单最终金额'
) COMMENT '各地区订单统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_user_order_amount_all_nd;
CREATE TABLE ads_user_order_amount_all_nd
(
    `dt`                             VARCHAR(255)         COMMENT '统计日期',
    `activity_reduce_amount_all_7d`  DECIMAL(16, 2) COMMENT '最近7日下单活动优惠总金额',
    `coupon_reduce_amount_all_7d`    DECIMAL(16, 2) COMMENT '最近7日下单优惠券优惠总金额',
    `order_total_amount_all_7d`      DECIMAL(16, 2) COMMENT '最近7日下单最终总金额',
    `activity_reduce_amount_all_30d` DECIMAL(16, 2) COMMENT '最近30日下单活动优惠总金额',
    `coupon_reduce_amount_all_30d`   DECIMAL(16, 2) COMMENT '最近30日下单优惠券优惠总金额',
    `order_total_amount_all_30d`     DECIMAL(16, 2) COMMENT '最近30日下单最终总金额'
) COMMENT '近期优惠和消费总金额'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_stats_top10_by_cate;
CREATE TABLE ads_trade_stats_top10_by_cate(
    `dt`                      VARCHAR(255) COMMENT '统计日期',
    `recent_days`             BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `category1_id`            VARCHAR(255) COMMENT '一级分类id',
    `category1_name`          VARCHAR(255) COMMENT '一级分类名称',
    `category2_id`            VARCHAR(255) COMMENT '二级分类id',
    `category2_name`          VARCHAR(255) COMMENT '二级分类名称',
    `category3_id`            VARCHAR(255) COMMENT '三级分类id',
    `category3_name`          VARCHAR(255) COMMENT '三级分类名称',
    `order_refund_count`      BIGINT COMMENT '退单总数',
    `order_refund_user_count` BIGINT COMMENT '退单总人数'
) COMMENT '各品类商品退单数统计TOP10'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_stats_by_cate_all;
CREATE TABLE ads_trade_stats_by_cate_all
(
    `dt`                          VARCHAR(255) COMMENT '统计日期',
    `recent_days`                 BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `order_count_all`             BIGINT COMMENT '订单总数',
    `order_user_count_all`        BIGINT COMMENT '订单总人数',
    `order_refund_count_all`      BIGINT COMMENT '退单总数',
    `order_refund_user_count_all` BIGINT COMMENT '退单总人数'
) COMMENT '各分类商品交易统计'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_stats_by_tm_top10;
CREATE TABLE ads_trade_stats_by_tm_top10
(
    `dt`                      VARCHAR(255) COMMENT '统计日期',
    `recent_days`             BIGINT COMMENT '最近天数,1:最近1天,7:最近7天,30:最近30天',
    `tm_id`                   VARCHAR(255) COMMENT '品牌ID',
    `tm_name`                 VARCHAR(255) COMMENT '品牌名称',
    `order_refund_count`      BIGINT COMMENT '退单数'
) COMMENT '各品牌退单top10'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_user_sku_order_by_tm_30d;
CREATE TABLE ads_trade_user_sku_order_by_tm_30d(
    `user_id`                    VARCHAR(255) COMMENT '用户id',
    `tm_id`                      VARCHAR(255) COMMENT '品牌id',
    `tm_name`                    VARCHAR(255) COMMENT '品牌名称',
    `tm_total_amount_30d`        DECIMAL(16, 2) COMMENT '最近30日下单最终金额'
) COMMENT '各品牌近30天下单总金额表'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_user_sku_order_by_cate_30d;
CREATE TABLE ads_trade_user_sku_order_by_cate_30d(
    `user_id`                    VARCHAR(255) COMMENT '用户id',
    `category1_id`               VARCHAR(255) COMMENT '一级分类id',
    `category1_name`             VARCHAR(255) COMMENT '一级分类名称',
    `category2_id`               VARCHAR(255) COMMENT '一级分类id',
    `category2_name`             VARCHAR(255) COMMENT '一级分类名称',
    `category3_id`               VARCHAR(255) COMMENT '一级分类id',
    `category3_name`             VARCHAR(255) COMMENT '一级分类名称',
    `cate_total_amount_30d`     DECIMAL(16, 2) COMMENT '最近30日下单最终金额'
) COMMENT '各品类近30天下单总金额表'
  charset=utf8mb4;

DROP TABLE IF EXISTS dim_user_zip;
CREATE TABLE dim_user_zip
(
    `id`           VARCHAR(255) COMMENT '用户id',
    `login_name`   VARCHAR(255) COMMENT '用户名称',
    `nick_name`    VARCHAR(255) COMMENT '用户昵称',
    `name`         VARCHAR(255) COMMENT '用户姓名',
    `phone_num`    VARCHAR(255) COMMENT '手机号码',
    `email`        VARCHAR(255) COMMENT '邮箱',
    `user_level`   VARCHAR(255) COMMENT '用户等级',
    `birthday`     VARCHAR(255) COMMENT '生日',
    `gender`       VARCHAR(255) COMMENT '性别',
    `create_time`  VARCHAR(255) COMMENT '创建时间',
    `operate_time` VARCHAR(255) COMMENT '操作时间',
    `start_date`   VARCHAR(255) COMMENT '开始日期',
    `end_date`     VARCHAR(255) COMMENT '结束日期'
) COMMENT '用户表'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_comment_info_inc;
CREATE TABLE ads_comment_info_inc
(
    `user_id`             VARCHAR(255) COMMENT '用户id',
    `sku_id`              VARCHAR(255) COMMENT 'sku_id',
    `spu_id`              VARCHAR(255) COMMENT 'spu_id',
    `order_id`            VARCHAR(255) COMMENT 'order_id',
    `comment_txt`         VARCHAR(1000) COMMENT '评论'
) COMMENT '评价表'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_sku_full;
CREATE TABLE ads_sku_full
(
    `id`                   VARCHAR(255) COMMENT 'sku_id',
    `price`                DECIMAL(16, 2) COMMENT '商品价格',
    `sku_name`             VARCHAR(255) COMMENT '商品名称',
    `sku_desc`             VARCHAR(1000) COMMENT '商品描述',
    `weight`               DECIMAL(16, 2) COMMENT '重量',
    `spu_id`               VARCHAR(255) COMMENT 'spu编号',
    `spu_name`             VARCHAR(255) COMMENT 'spu名称',
    `category3_id`         VARCHAR(255) COMMENT '三级分类id',
    `category3_name`       VARCHAR(255) COMMENT '三级分类名称',
    `category2_id`         VARCHAR(255) COMMENT '二级分类id',
    `category2_name`       VARCHAR(255) COMMENT '二级分类名称',
    `category1_id`         VARCHAR(255) COMMENT '一级分类id',
    `category1_name`       VARCHAR(255) COMMENT '一级分类名称',
    `tm_id`                VARCHAR(255) COMMENT '品牌id',
    `tm_name`              VARCHAR(255) COMMENT '品牌名称',
    `create_time`          VARCHAR(255) COMMENT '创建时间'
) COMMENT '商品维度表'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_order_detail_inc;
CREATE TABLE ads_trade_order_detail_inc
(
    `id`                    VARCHAR(255) COMMENT '编号',
    `order_id`              VARCHAR(255) COMMENT '订单id',
    `user_id`               VARCHAR(255) COMMENT '用户id',
    `sku_id`                VARCHAR(255) COMMENT '商品id',
    `province_id`           VARCHAR(255) COMMENT '省份id',
    `activity_id`           VARCHAR(255) COMMENT '参与活动规则id',
    `activity_rule_id`      VARCHAR(255) COMMENT '参与活动规则id',
    `coupon_id`             VARCHAR(255) COMMENT '使用优惠券id',
    `date_id`               VARCHAR(255) COMMENT '下单日期id',
    `create_time`           VARCHAR(255) COMMENT '下单时间',
    `source_id`             VARCHAR(255) COMMENT '来源编号',
    `source_type_code`      VARCHAR(255) COMMENT '来源类型编码',
    `source_type_name`      VARCHAR(255) COMMENT '来源类型名称',
    `sku_num`               BIGINT COMMENT '商品数量',
    `split_original_amount` DECIMAL(16, 2) COMMENT '原始价格',
    `split_activity_amount` DECIMAL(16, 2) COMMENT '活动优惠分摊',
    `split_coupon_amount`   DECIMAL(16, 2) COMMENT '优惠券优惠分摊',
    `split_total_amount`    DECIMAL(16, 2) COMMENT '最终价格分摊'
) COMMENT '交易域下单明细事务事实表'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_trade_cart_full;
CREATE TABLE ads_trade_cart_full
(
    `id`       VARCHAR(255) COMMENT '编号',
    `user_id`  VARCHAR(255) COMMENT '用户id',
    `sku_id`   VARCHAR(255) COMMENT '商品id',
    `sku_name` VARCHAR(255) COMMENT '商品名称',
    `sku_num`  BIGINT COMMENT '加购物车件数',
    `dt`       VARCHAR(255) COMMENT '日期'
) COMMENT '交易域购物车周期快照事实表'
  charset=utf8mb4;

DROP TABLE IF EXISTS ads_traffic_page_view_inc;
CREATE TABLE ads_traffic_page_view_inc
(
    `province_id`    VARCHAR(255) COMMENT '省份id',
    `brand`          VARCHAR(255) COMMENT '手机品牌',
    `channel`        VARCHAR(255) COMMENT '渠道',
    `is_new`         VARCHAR(255) COMMENT '是否首次启动',
    `model`          VARCHAR(255) COMMENT '手机型号',
    `mid_id`         VARCHAR(255) COMMENT '设备id',
    `operate_system` VARCHAR(255) COMMENT '操作系统',
    `user_id`        VARCHAR(255) COMMENT '用户id',
    `version_code`   VARCHAR(255) COMMENT 'app版本号',
    `page_item`      VARCHAR(255) COMMENT '目标id ',
    `page_item_type` VARCHAR(255) COMMENT '目标类型',
    `last_page_id`   VARCHAR(255) COMMENT '上页类型',
    `page_id`        VARCHAR(255) COMMENT '页面ID ',
    `source_type`    VARCHAR(255) COMMENT '来源类型',
    `date_id`        VARCHAR(255) COMMENT '日期id',
    `view_time`      VARCHAR(255) COMMENT '跳入时间',
    `session_id`     VARCHAR(255) COMMENT '所属会话id',
    `during_time`    BIGINT COMMENT '持续时间毫秒',
    `dt`             VARCHAR(255) COMMENT '日期'
) COMMENT '页面日志表'
  charset=utf8mb4;