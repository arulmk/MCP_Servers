from src.medi_mcp.server import mcp


def test_mcp_instance_name():
    assert mcp.name == "MedicineExtractor"
