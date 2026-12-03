# BaseMapGetBaseRowIndex Method

| BaseMapGetBaseRowIndex Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the first row index in base view for a certain derived row index.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BaseMap Class](T_Spotfire_Dxp_Data_BaseMap.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)