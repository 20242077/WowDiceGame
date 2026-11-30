"""보드 모음

새 보드를 만들면 core/registry.py의 BOARDS에 등록할 것
0번 칸이 출발, 마지막 칸이 도착. 출발·도착 칸은 일반 칸으로 두는 걸 추천
"""

from game.core.state import Board, Tile

# 보드 설계도에서 쓰는 한 글자 약어 → TileKind id
LEGEND: dict[str, str] = {
    ".": "core:normal",
    "c": "wdc:cash_normal",
    "l": "wdc:cash_lucky",
    "b": "wdc:cash_bonus",
    "J": "wdc:cash_jackpot",
    "i": "wdc:cash_invest",
    "t": "wdc:cash_treasure",
    "g": "wdc:cash_blessing",
    "d": "wdc:cash_contract",
    "F": "wdc:event_fate_dice",
    "j": "wdc:event_judgment",
    "T": "wdc:event_temptation",
    "X": "wdc:event_crossroads",
    "R": "wdc:event_time_rift",
    "C": "wdc:event_cursed_contract",
    "L": "wdc:event_lost_treasure",
    "E": "wdc:event_exchange",
    "r": "wdc:event_relic",
    "M": "wdc:event_mischief",
    "S": "wdc:salomon_altar",
}


def _snake(layout: str, width: int = 10) -> Board:
    """설계도 문자열을 지그재그 보드로 만든다. 공백·줄바꿈은 무시"""
    kinds = [LEGEND[ch] for ch in layout if not ch.isspace()]
    tiles: list[Tile] = []
    for i, kind in enumerate(kinds):
        row = i // width
        col = i % width if row % 2 == 0 else width - 1 - i % width
        tiles.append(Tile(kind, (col, row)))
    return Board(tiles)


def _spiral(layout: str, size: int) -> Board:
    """설계도 문자열을 size×size 바깥 테두리부터 안쪽으로 감기는 나선 보드로 만든다"""
    kinds = [LEGEND[ch] for ch in layout if not ch.isspace()]
    coords: list[tuple[int, int]] = []
    top, left, bottom, right = 0, 0, size - 1, size - 1
    while top <= bottom and left <= right:
        coords += [(c, top) for c in range(left, right + 1)]
        coords += [(right, r) for r in range(top + 1, bottom + 1)]
        if top < bottom:
            coords += [(c, bottom) for c in range(right - 1, left - 1, -1)]
        if left < right:
            coords += [(left, r) for r in range(bottom - 1, top, -1)]
        top, left, bottom, right = top + 1, left + 1, bottom - 1, right - 1
    if len(kinds) > len(coords):
        raise ValueError(f"칸 {len(kinds)}개는 {size}×{size} 나선에 안 들어감")
    return Board([Tile(kind, coords[i]) for i, kind in enumerate(kinds)])


# 예시 보드
def basic_board() -> Board:
    tiles: list[Tile] = []
    for i in range(30):
        kind = "core:coin" if i % 5 == 4 else "core:normal"
        row = i // 10
        col = i % 10 if row % 2 == 0 else 9 - i % 10
        tiles.append(Tile(kind, (col, row)))
    return Board(tiles)


def wdc_world() -> Board:
    """WDC 기본 보드. 40칸, 캐시와 이벤트가 골고루. 중반에 살로몬의 제단"""
    return _snake(
        """
        . c F l . c j b i .
        . X c t M . c r R L
        . c T S . b E c d .
        J F . C l c M X g .
        """
    )


def wdc_heaven() -> Board:
    """천상. 30칸, 캐시와 축복이 넘치는 평화로운 보드"""
    return _snake(
        """
        . c g . b l j g c .
        t . g L c . b r g J
        . l c g . j b c g .
        """
    )


def wdc_abyss() -> Board:
    """심연. 36칸 나선(6×6), 계약과 유혹, 장난투성이. 정중앙 직전에 살로몬의 제단"""
    return _spiral(
        """
        . T d M C . d F
        T E . M d C R .
        T M d E C F . d
        X M d . S J r .
        L C . .
        """,
        size=6,
    )


def wdc_sprint() -> Board:
    """단판 테스트용. 15칸짜리 짧은 보드에 이벤트를 몰아넣음"""
    return _snake(". F X R M E r T C j L S J t .", width=5)
