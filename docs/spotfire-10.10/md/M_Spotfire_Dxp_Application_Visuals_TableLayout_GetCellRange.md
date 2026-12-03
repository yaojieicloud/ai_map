# TableLayoutGetCellRange Method (Point)

| TableLayoutGetCellRange Method (Point) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the cell at a given point.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TableLayout Class](T_Spotfire_Dxp_Application_Visuals_TableLayout.md)GetCellRange Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)