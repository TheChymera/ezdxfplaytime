import ezdxf

doc = ezdxf.new()
doc = ezdxf.new("R12")
doc = ezdxf.new(setup=True)
msp = doc.modelspace()
msp.add_line((0, 0), (1, 0), dxfattribs={"layer": "MyLayer"})

doc.saveas("new_name.dxf")
doc.save()
