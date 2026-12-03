# TableLayoutGetCellRange Method (Point)

| TableLayoutGetCellRange Method (Point) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the cell at a given point.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableLayout Class](T_Spotfire_Dxp_Application_Visuals_TableLayout.md)GetCellRange Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)