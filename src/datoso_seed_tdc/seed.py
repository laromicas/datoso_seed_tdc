"""The 2.0 definition of the seed (datoso 2 uses it from phase 8 of the overhaul; until then the 1.x modules)."""
from datoso.seed import DatInfo, FetchContext, NameContext, NameParts, SeedDefinition, Source

from datoso_seed_tdc import __description__, __version__

URL = 'http://www.totaldoscollection.org/nugnugnug/tdc_daily_paths.zip'


def name(dat: DatInfo, _ctx: NameContext) -> NameParts:
    """Name the only DAT of TDC."""
    return NameParts(company='IBM', system='PC and Compatibles', suffixes=('Total DOS Collection',),
                     system_type='Computer', full_name=f'{dat.name} - {dat.full_name}', date=dat.header.get('date'))


def fetch(ctx: FetchContext) -> None:
    """Download the daily build."""
    ctx.extract(ctx.download(URL))


SEED = SeedDefinition(
    name='tdc', prefix='tdc', description=__description__, version=__version__,
    fetch=fetch,
    sources=(Source(folder='', namer=name),),
    rules=({'name': 'TDC', 'key': 'homepage', 'operator': 'contains', 'value': 'totaldoscollection'},),
)
