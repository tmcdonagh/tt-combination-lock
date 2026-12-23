![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg) ![](../../workflows/fpga/badge.svg)

# Combination lock

A lock with eight switches and one right combination, which you choose. Nothing to plug in.

![Switches being flipped until the lock opens and shows an O](docs/demo.gif)

This is a [Tiny Tapeout](https://tinytapeout.com) design: five logic cells that can be loaded onto an FPGA today, or made into a real chip. There is no processor and no software in it.

## Set your own code

1. Press **Use this template** at the top of this page, then **Create a new repository**. Keep it public.
2. In your new repo, open [src/project.v](src/project.v), press the pencil, and change the code near the top:

   ```verilog
   localparam [7:0] CODE = 8'b1010_0110;
   ```

   `8'b` means that eight binary digits follow: 1 is on and 0 is off. The first digit is switch 1, and the `_` is only there to make it easier to read.
3. Press **Commit changes**. GitHub now builds your chip and your FPGA file. This takes about 10 minutes, and you can watch it in the **Actions** tab.
4. Open [flash.mcdonaghcorp.com](https://flash.mcdonaghcorp.com), paste the link of your repo, and load it onto a Tiny Tapeout FPGA board.

If something goes wrong with your code, the Actions tab says what to change.

## Using it

You only need a Tiny Tapeout FPGA board.

The display is dark while the lock is closed. When all eight switches are right, it shows an O and the dot lights up. The dot is output 8, so you could wire it to something that has to stay off without the code.

With the code above, switches 1, 3, 6 and 7 have to be on, and the others off. There are 256 combinations.

If your repo is public, so is your code. Real chips have the same problem: anybody with a good microscope can read what is wired into them.

## How it works

The whole lock is one line:

```verilog
wire open = (switches == CODE);
```

It becomes one big AND gate that wants all eight switches to be right, with a NOT gate for every switch that has to be off. It doesn't remember anything, so it doesn't need a clock.

- [src/project.v](src/project.v) is the whole design.

Your code isn't stored in a memory. A different code gives a chip with different gates.

## Now try changing...

From easy to hard. The checks on GitHub don't mind any of these.

1. **The code.** Pick your own.
2. **The sign.** Show something other than an O when it opens.
3. **Closed.** The display is dark while the lock is closed. Make it show an L.
4. **A spare key.** Make a second code open it too.
5. **Two steps.** Make it open only if somebody set another code first. Now the lock has to remember something, so it needs a clock: set `clock_hz` in [info.yaml](info.yaml) to `10000`. The latch in [Logic gates](https://github.com/tmcdonagh/tt-logic-gates) shows how to remember.

## Make it a real chip

A design on an FPGA is gone when you load the next one. To have your code in silicon for good, submit it to a Tiny Tapeout shuttle:

1. Give your design its own name. It has to start with `tt_um_`, and has to be the same in two places: `top_module` in [info.yaml](info.yaml) and the `module` line in [src/project.v](src/project.v). For example `tt_um_yourgithubname_combination_lock`.
2. Put your own title, author and description in [info.yaml](info.yaml), and describe what you changed in [docs/info.md](docs/info.md).
3. For a 3D view of your chip, turn on GitHub Pages: **Settings**, **Pages**, and choose **GitHub Actions** as the source. Until you do, the last step of the gds action (`viewer`) fails. The FPGA flasher doesn't mind that.
4. Check that the gds, docs and test actions are green, then submit your repo at [app.tinytapeout.com](https://app.tinytapeout.com). Submitting costs money.

An FPGA starts with everything at zero and a chip starts out random, so reset every register you add.

## Testing on your own computer

With Icarus Verilog and Python installed:

```
cd test
pip install -r requirements.txt
make          # what GitHub runs
make strict   # also checks that your code opens it and the other 255 do not
```

`make strict` stops passing once you change how the design works. That's fine.

## AI Usage

This project uses AI heavily. Thomas McDonagh came up with the idea, chose how the lock should work and approved the design. Claude (Opus 5.6) wrote the Verilog, the tests and the documentation, apart from the parts listed under Credits.

## Credits

- The project layout is Tiny Tapeout's [Verilog template](https://github.com/TinyTapeout/ttsky-verilog-template) (Apache 2.0).

The rest was made for this project, as described under AI Usage. License: [Apache 2.0](LICENSE).
