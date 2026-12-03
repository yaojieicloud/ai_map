# IndexSetGetSubsetCount Method

| IndexSetGetSubsetCount Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the number of indexes in a subset defined by thestartIndexandendIndexarguments.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)