# TableLayoutGetCellRange Method (Point)

| TableLayoutGetCellRange Method (Point) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the cell at a given point.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public CellRange GetCellRange( Point point )
```

##### Parameters
pointType:System.DrawingPointThe point.
##### Return Value
Type:[CellRange](T_Spotfire_Dxp_Application_Visuals_CellRange.md)A cell range. This cell range can be[Empty](P_Spotfire_Dxp_Application_Visuals_CellRange_Empty.md)if the point is outside of the bounds of the layout.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableLayout Class](T_Spotfire_Dxp_Application_Visuals_TableLayout.md)GetCellRange Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)