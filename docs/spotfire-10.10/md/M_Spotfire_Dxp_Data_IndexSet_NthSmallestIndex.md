# IndexSetNthSmallestIndex Method

| IndexSetNthSmallestIndex Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the Nth smallest index.Caution:This method is slow (linear time), so you must ensure that your

            algorithm (or the one using your algorithm) never calls this method

            many times, which could result in quadratic time.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)