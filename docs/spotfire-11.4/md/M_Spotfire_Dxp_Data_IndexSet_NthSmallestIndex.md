# IndexSetNthSmallestIndex Method

| IndexSetNthSmallestIndex Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the Nth smallest index.Caution:This method is slow (linear time), so you must ensure that your

            algorithm (or the one using your algorithm) never calls this method

            many times, which could result in quadratic time.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public int NthSmallestIndex( int indexOrdinalNumber )
```

##### Parameters
indexOrdinalNumberType:SystemInt32Index ordinal number. The valid range is 1 to Count.
##### Return Value
Type:Int32The index with the specified ordinal number.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfindexOrdinalNumberis <=0 or >[Count](P_Spotfire_Dxp_Data_IndexSet_Count.md). |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)