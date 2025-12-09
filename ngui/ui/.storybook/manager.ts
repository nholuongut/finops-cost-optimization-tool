import { create } from "@storybook/theming/create";
import { addons } from "@storybook/manager-api";

addons.setConfig({
  theme: create({
    base: "light",
    brandTitle: "nholuongut OptScale",
    brandUrl: "https://optscale.nholuongut.com/",
    barSelectedColor: "#184286"
  })
});
