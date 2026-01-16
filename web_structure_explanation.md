# Web目录结构及前后端联调说明

## 一、Web目录结构说明

### 1. 顶层web目录
```
src\web\
├── .keep                    # 占位文件，保持空目录存在
└── tcs-frontend\            # 前端项目主目录
```

### 2. 前端项目目录 (tcs-frontend)
```
tcs-frontend\
├── .gitignore              # Git忽略配置
├── README.md               # 项目说明文档
├── index.html              # HTML入口文件
├── jsconfig.json           # JavaScript配置文件
├── package-lock.json       # 依赖锁定文件
├── package.json            # 项目依赖和脚本配置
├── public\
│   └── favicon.ico         # 网站图标
├── src\                    # 源代码目录
│   ├── App.vue             # 主应用组件
│   ├── assets\             # 静态资源
│   │   ├── base.css        # 基础样式
│   │   ├── logo.svg        # 项目Logo
│   │   └── main.css        # 主样式文件
│   ├── components\         # Vue组件目录
│   │   ├── HelloWorld.vue  # 示例组件
│   │   ├── TheWelcome.vue  # 欢迎页面组件
│   │   ├── WelcomeItem.vue # 欢迎页面子组件
│   │   └── icons\          # 图标组件目录
│   │       ├── IconCommunity.vue
│   │       ├── IconDocumentation.vue
│   │       ├── IconEcosystem.vue
│   │       ├── IconSupport.vue
│   │       └── IconTooling.vue
│   └── main.js             # 应用入口文件
└── vite.config.js          # Vite构建工具配置
```

#### 2.1 components目录说明
- **HelloWorld.vue**: Vue项目默认的示例组件，显示欢迎信息
- **TheWelcome.vue**: 欢迎页面组件，展示项目文档和工具信息
- **WelcomeItem.vue**: 欢迎页面的子组件
- **icons/**: 包含各种SVG图标组件，用于欢迎页面

#### 2.2 assets目录说明
- **base.css**: 定义基础样式规则
- **logo.svg**: 项目Logo矢量图
- **main.css**: 主要样式文件，包含全局样式

#### 2.3 依赖和配置说明
- **package.json**: 定义项目依赖（Vue 3、Chart.js、Socket.io-client）和构建脚本
- **vite.config.js**: Vite构建工具配置，设置路径别名和插件
- **index.html**: 项目HTML模板，定义页面基本结构

## 二、前后端架构和数据流

### 2.1 后端架构 (Flask)
- **API接口**: 提供RESTful API和WebSocket接口
- **数据库**: 使用SQLAlchemy ORM操作SQLite数据库
- **温控模型**: ThermalChamberSimulator实现物理仿真
- **实时通信**: 使用Flask-SocketIO实现前后端实时数据传输

### 2.2 前端架构 (Vue 3)
- **组件化**: 使用Vue 3 Composition API和组件化开发
- **数据可视化**: 使用Chart.js实现温度曲线图表
- **状态管理**: 通过API调用管理应用状态
- **实时更新**: 使用Socket.io-client接收实时数据

### 2.3 数据流向
1. **配方管理流程**:
   - 前端 → 发送配方数据 → Flask后端 → 存储到SQLite数据库
   - 前端 ← 获取配方列表 ← Flask后端 ← 从SQLite数据库查询

2. **温控模拟流程**:
   - 前端 → 启动指令 → Flask后端 → 触发ThermalChamberSimulator
   - 模拟器 → 计算温度数据 → Flask后端 → 通过SocketIO → 前端图表显示

## 三、前后端联调测试

### 3.1 API接口测试
- **配方管理接口**: `/api/recipe/`
  - GET / - 获取所有配方
  - POST / - 添加新配方

- **温控模拟接口**: `/api/control/`
  - GET /status - 获取当前状态
  - POST /start - 启动温控模拟
  - POST /stop - 停止温控模拟

### 3.2 联调测试结果
通过`test_api.py`脚本测试结果：
- 配方管理API正常工作（添加、查询）
- 温控模拟API正常工作（启动、状态查询、停止）
- 前后端数据传输正常

### 3.3 前端组件测试
- 已创建`APITestDemo.vue`组件用于测试API连接
- 组件包含配方管理测试和温控模拟测试功能
- 使用Axios进行HTTP请求，与后端API交互

## 四、项目运行机制

### 4.1 后端启动
- Flask应用监听5000端口
- 初始化数据库连接
- 启动SocketIO服务
- 注册API路由

### 4.2 前端启动
- Vite开发服务器监听3000端口（默认）
- 加载Vue组件
- 建立与后端的API和WebSocket连接
- 渲染用户界面

### 4.3 前后端通信
- 配方管理：通过RESTful API进行同步数据交互
- 实时数据：通过WebSocket进行异步数据推送
- 控制指令：通过API发送控制命令