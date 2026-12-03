# IndexSetNthSmallestIndex Method

| IndexSetNthSmallestIndex Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the Nth smallest index.Caution:This method is slow (linear time), so you must ensure that your

            algorithm (or the one using your algorithm) never calls this method

            many times, which could result in quadratic time.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)