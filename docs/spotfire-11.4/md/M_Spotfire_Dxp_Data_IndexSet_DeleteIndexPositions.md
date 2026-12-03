# IndexSetDeleteIndexPositions Method

| IndexSetDeleteIndexPositions Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Deletes a range of index positions. Existing indexes from
```csharp
startIndex+count
```
and above are moved down.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)