# IndexSetDeleteIndexPositions Method

| IndexSetDeleteIndexPositions Method | Spotfire 15.1 API Reference |
| --- | --- |
Deletes a range of index positions. Existing indexes from
```csharp
startIndex+count
```
and above are moved down.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)