import genesis as gs
import torch

# 1. GPUが認識されているかチェック
print(f"CUDA利用可能か: {torch.cuda.is_available()}")
print(f"使用GPU: {torch.cuda.get_device_name(0)}")

# 2. Genesisの初期化（GPUモード）
gs.init(backend=gs.gpu)

# 3. シーン（仮想世界）の作成
scene = gs.Scene(show_viewer=True)

# 4. 地面を追加
scene.add_entity(gs.morphs.Plane())

# 5. テンセグリティ構造：2本の支柱（圧縮を担う）
print("支柱を作成中...")
strut1 = scene.add_entity(
    gs.morphs.Cylinder(
        pos=(0, 0, 1.5),      # 空中に配置
        height=0.5,           # 棒の長さ
        radius=0.05,          # 棒の太さ
        euler=(90, 0, 0)      # 横向きに回転
    )
)
strut2 = scene.add_entity(
    gs.morphs.Cylinder(
        pos=(0, 0, 2.5),      # 上の棒
        height=0.5,
        radius=0.05,
        euler=(90, 90, 0)     # 違う向きに回転
    )
)

# 6. シミュレーションのビルドと実行
print("シミュレーション開始...")
scene.build()

# 無限ループで物理演算を実行
# ここでは重力で棒が落下する様子を観察します
# 次のステップ：紐（Constraint）を追加して空中で静止させる
while True:
    scene.step()