#include "utils/lvgl_wrapper.hpp"
#include <demos/widgets/lv_demo_widgets.h>

int main()
{
    lvgl::create_window(800, 520);

    //lv_demo_widgets();
    // lv_demo_stress();
    // lv_demo_benchmark();
    // lv_example_label_1();
    // lv_example_button_1();

    auto btn = lv_button_create(lv_screen_active());

    while (1) {
        lvgl::update_window();
    }
}
