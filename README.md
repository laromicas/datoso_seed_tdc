![Datoso](https://github.com/laromicas/datoso/blob/master/bearlogo.png?raw=true)

# Datoso Seed TDC

[Datoso](https://github.com/laromicas/datoso) is a Python command line tool that downloads DAT files and organizes
them into a [ROMVault](https://www.romvault.com/)-compatible DatRoot.
This seed adds the [Total DOS Collection](http://www.totaldoscollection.org/) DATs.

## What it fetches

The Total DOS Collection is a curated archive of every DOS and bootable game made for the IBM PC and compatibles,
including every unique revision of commercial, shareware and freeware games. The seed downloads its daily DAT
(`tdc_daily_paths.zip`, DOSCenter format) and organizes it into
`Computer/IBM/PC and Compatibles/Total DOS Collection/`. It has no options of its own.

## Installation

Requires Python 3.11+. Use pip (a virtual environment is recommended):

```bash
pip install datoso-seed-tdc
pip install "datoso[tdc]"   # same, through datoso's extras
```

## Usage

```bash
datoso tdc --fetch --process   # or -f -p
datoso tdc -h                  # every option
```

See [Datoso](https://github.com/laromicas/datoso) for configuration and the other commands.

## TODO

- Tests

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
Please make sure to update tests as appropriate.

## License

[MIT](https://choosealicense.com/licenses/mit/)
