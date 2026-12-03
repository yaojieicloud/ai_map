# CellRange Constructor (Int32, Int32, Int32, Int32)

| CellRange Constructor (Int32, Int32, Int32, Int32) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[CellRange](T_Spotfire_Dxp_Application_Visuals_CellRange.md)struct.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public CellRange( int firstRowIndex, int firstColumnIndex, int lastRowIndex, int lastColumnIndex )
```

##### Parameters
firstRowIndexType:SystemInt32The index of the first row.firstColumnIndexType:SystemInt32The index of the first column.lastRowIndexType:SystemInt32The index of the last row.lastColumnIndexType:SystemInt32The index of the last column.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | lastRowIndexis less thanfirstRowIndex, orlastColumnIndexis less thanfirstColumnIndex |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CellRange Structure](T_Spotfire_Dxp_Application_Visuals_CellRange.md)CellRange Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)