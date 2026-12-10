# ESP32 board photo and pinout

**Goal.** Identify the AZ-Delivery ESP32 Dev Kit C V2 with USB-C
(ASIN B0D8WB3C22) and find its pins before wiring.

1. Locate the USB-C connector, BOOT and RST buttons and headers with the [USB-C board photograph](azdelivery-board-photo.jpg).
2. Locate 3V3, GND and the GPIO named in your exercise with the [pinout](azdelivery-pinout.png).
3. Compare the pin labels with your board.

   → Expect: The illustration shows the pin labels with an older connector.

## Check the serial driver

**Goal.** Use a driver that matches your board if a new serial port does not appear.

1. Check the bridge chip on your board.
2. Install the [Silicon Labs CP210x driver](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers?tab=downloads) for CP2102 or CP2104.

   → Expect: A new serial port appears when you connect the board.

**Attribution:** AZ-Delivery photo and pinout, figure 2.9.1 of the
[Dev Kit V2 manual](https://cdn.shopify.com/s/files/1/1509/1638/files/NEW-BA_DevKitV2_1.pdf?v=1732719514)
