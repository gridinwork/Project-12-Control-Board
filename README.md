# Control Board Aura

![Control Board Aura, top view, 3D](images/top_3d.png)

Control board PCB. / Печатная плата контроллера управления.

| | |
|---|---|
| Версия | v5, правка 3, 17.12.2026 |
| Плата | 160 × 36 × 1,6 мм, 2 слоя, медь 2 oz, детали с одной стороны |
| Питание | батарея 6S, 18–25,2 В, через плату батареи |
| Завод | JLCPCB |
| Состояние | проверка перед первым заказом, образцов нет |
| SHA-256 Gerber.zip | `4408fb9525188185aa891a1fdeec54b65a3a343a77d5fdaea3c23ff84e248280` |

Правка 3: гнездо дисплея J11 и прорезь под шлейф сдвинуты, остальные разъёмы на прежних местах. До заказа нужен образец дисплея, чтобы проверить длину шлейфа, и ответ завода о пояске переходов 0,15 мм (отверстие 0,3, площадка 0,6) при меди 2 oz.

Вторая плата: [Project-12-Battery-Board](https://github.com/gridinwork/Project-12-Battery-Board)

## Файлы
| Файл | Что это |
|---|---|
| [docs/requirements.md](docs/requirements.md) | ТЗ, электрические данные, защиты |
| [docs/power_budget.md](docs/power_budget.md) | бюджет питания |
| [docs/test_points.md](docs/test_points.md) | контрольные точки и ожидаемые значения |
| [docs/harness.md](docs/harness.md) | разъёмы и провода |
| [docs/mechanics.md](docs/mechanics.md) | размеры, места и высоты разъёмов |
| [docs/design_description.py](docs/design_description.py) | описание схемы текстом: каждый вывод → цепь |
| [docs/placement.json](docs/placement.json) | координаты деталей |
| [docs/DRC_EasyEDA.json](docs/DRC_EasyEDA.json) | отчёт DRC из EasyEDA; запись Netlist Error относится к справочным полям |
| [docs/schematic.pdf](docs/schematic.pdf) | схема по узлам |
| [docs/netlist.net](docs/netlist.net) | нетлист схемы |
| [docs/assembly_drawing.pdf](docs/assembly_drawing.pdf) | сборочный чертёж |
| [docs/datasheets.md](docs/datasheets.md) | ссылки на даташиты, 58 деталей |
| [hardware/BOM_full.xlsx](hardware/BOM_full.xlsx) | полный список деталей |
| [hardware/BOM_full.csv](hardware/BOM_full.csv) | полный список деталей, текстом |
| [hardware/P12_CTRL_v5.epro2](hardware/P12_CTRL_v5.epro2) | проект EasyEDA Pro |
| [hardware/BOM_JLCPCB.xlsx](hardware/BOM_JLCPCB.xlsx) | BOM для завода |
| [hardware/BOM_JLCPCB.csv](hardware/BOM_JLCPCB.csv) | BOM для завода, текстом |
| [hardware/CPL_JLCPCB.xlsx](hardware/CPL_JLCPCB.xlsx) | расстановка для завода |
| [hardware/CPL_JLCPCB.csv](hardware/CPL_JLCPCB.csv) | расстановка для завода, текстом |
| [hardware/Gerber.zip](hardware/Gerber.zip) | Gerber для завода, те же файлы россыпью в hardware/gerber/ |
| [images/connectors.png](images/connectors.png) | подписи разъёмов |
| [images/block_diagram.png](images/block_diagram.png) | структурная схема |
| [images/board_size.png](images/board_size.png) | размеры |
| [images/top_3d.png](images/top_3d.png) | вид сверху, 3D с деталями |
| [images/top.png](images/top.png) | вид сверху без деталей |
| [images/bottom.png](images/bottom.png) | вид снизу |
| [3d/P12_CTRL_v5.step](3d/P12_CTRL_v5.step) | 3D-модель платы |
| [previous_reviews/board_log.md](previous_reviews/board_log.md) | журнал платы и открытые замечания: открыть в конце |
| [hardware/gerber/](hardware/gerber) | слои Gerber, сверловка и нетлист платы `FlyingProbeTesting.json` |

В документах встречаются прежние имена файлов на русском, соответствие в таблице выше. В железе не испытано. / Not tested in hardware.
