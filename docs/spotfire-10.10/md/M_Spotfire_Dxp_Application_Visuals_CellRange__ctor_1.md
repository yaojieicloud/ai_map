# CellRange Constructor (Int32, Int32, Int32, Int32)

| CellRange Constructor (Int32, Int32, Int32, Int32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[CellRange](T_Spotfire_Dxp_Application_Visuals_CellRange.md)struct.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CellRange Structure](T_Spotfire_Dxp_Application_Visuals_CellRange.md)CellRange Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)