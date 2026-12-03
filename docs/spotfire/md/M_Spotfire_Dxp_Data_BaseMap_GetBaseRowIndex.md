# BaseMapGetBaseRowIndex Method

| BaseMapGetBaseRowIndex Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the first row index in base view for a certain derived row index.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int GetBaseRowIndex( int derivedRowIndex )
```

##### Parameters
derivedRowIndexType:SystemInt32A derived row index.
##### Return Value
Type:Int32A row index in the base view; -1 if thederivedRowIndexdoes not exist.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BaseMap Class](T_Spotfire_Dxp_Data_BaseMap.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)