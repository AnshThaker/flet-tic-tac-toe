import flet as ft
from elements import Cell, Row
from game import Game

def main(page: ft.Page):
    game = Game()
    page.title = "Tic Tac Toe"
    page.theme_mode = ft.ThemeMode.DARK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    turn_row = ft.Row(
        controls=[
            ft.Image(src="cross_pale.png", width=24),
            ft.Text("Turn", size=24)
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    def cell_click(e):
        if e.control.can_click:
            if game.current_player == "X":
                e.control.content = ft.Image(src="cross_grey.png", fit=ft.BoxFit.CONTAIN)
                game.board[e.control.cell_number - 1] = "X"
            else:
                e.control.content = ft.Image(src="circle.png", fit=ft.BoxFit.CONTAIN)
                game.board[e.control.cell_number - 1] = "O"
            e.control.can_click = False
            e.control.update()
            winner = game.check_winner()
            if winner:
                # turn_row.controls[0].src = "cross_pale.png" if winner == "X" else "circle.png"
                turn_row.controls[1].value = f"wins!"
                turn_row.update()
                for cell in cells:
                    cell.can_click = False
                    cell.update()
            elif game.check_draw():
                turn_row.controls[0].src = "draw.png"
                turn_row.controls[0].width = 48
                turn_row.controls[1].value = "Draw!"
                turn_row.update()
            else:
                game.next_turn()
                turn_row.controls[0].src = "cross_pale.png" if game.current_player == "X" else "circle.png"
                turn_row.update()

    def restart_game(e):
        game.reset_game()
        turn_row.controls[0].src = "cross_pale.png"
        turn_row.controls[0].width = 24
        turn_row.controls[1].value = "Turn"
        turn_row.update()
        for cell in cells:
            cell.content = None
            cell.can_click = True
            cell.update()


    # starts from 1 (top left) to 9 (bottom right)
    # 2 is top middle
    cells = [
        Cell(1, 1, cell_click), Cell(2, 2, cell_click), Cell(3, 3, cell_click),
        Cell(1, 4, cell_click), Cell(2, 5, cell_click), Cell(3, 6, cell_click),
        Cell(4, 7, cell_click), Cell(4, 8, cell_click), Cell(5, 9, cell_click),
    ]

    game_row_1 = Row(
        controls=[
            cells[0],
            cells[1],
            cells[2],
        ]
    )
    game_row_2 = Row(
        controls=[
            cells[3],
            cells[4],
            cells[5],
        ]
    )
    game_row_3 = Row(
        controls=[
            cells[6],
            cells[7],
            cells[8],
        ]
    )
    game_container_col = ft.Column(
        controls=[
            game_row_1,
            game_row_2,
            game_row_3,
        ],
        spacing=0
    )
    
    game_container = ft.Container(
        content=game_container_col,
        bgcolor="#33b5a4",
        aspect_ratio=1.0,
        padding=8,
        border_radius=10,
    )

    main_col = ft.Column(
        controls=[
            ft.Text("Tic-Tac-Toe", size=30),
            turn_row,
            ft.Container(
                content=game_container,
                expand=True,
                alignment=ft.Alignment.CENTER,
                padding=10,
                width=400,
                height=400
            ),
            ft.Button(content="Restart", icon=ft.Icons.REFRESH, on_click=restart_game)
        ],
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER
    )
    page.add(main_col)


if __name__ == "__main__":
    ft.run(main)
