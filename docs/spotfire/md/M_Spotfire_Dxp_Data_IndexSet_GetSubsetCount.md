# IndexSetGetSubsetCount Method

| IndexSetGetSubsetCount Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the number of indexes in a subset defined by thestartIndexandendIndexarguments.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int GetSubsetCount( int startIndex, int endIndex )
```

##### Parameters
startIndexType:SystemInt32Start index in subset.endIndexType:SystemInt32End index in subset.
##### Return Value
Type:Int32Number of indexes in subset.
## Remarks

---
If an IndexSet is not filled, GetSubsetCount(0,index) can 

            be used to retrieve the index (between 0 and Count - 1) for a particular

            index (between 0 and Capacity - 1).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)