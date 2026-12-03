# IndexSetDeleteIndexPositions Method

| IndexSetDeleteIndexPositions Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Deletes a range of index positions. Existing indexes from
```csharp
startIndex+count
```
and above are moved down.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void DeleteIndexPositions( int startIndex, int count )
```

##### Parameters
startIndexType:SystemInt32First index position to be deletedcountType:SystemInt32Number of index positions
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)