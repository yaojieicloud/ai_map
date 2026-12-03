# IndexSetGetSubsetCount Method

| IndexSetGetSubsetCount Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the number of indexes in a subset defined by thestartIndexandendIndexarguments.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)