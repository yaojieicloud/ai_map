# DataRowCursorMoveNext Method

| DataRowCursorMoveNext Method | Spotfire 15.1 API Reference |
| --- | --- |
Advances the enumerator to the next element of the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool MoveNext()
```

##### Return Value
Type:Booleanif the enumerator was successfully advanced to the next element;if the enumerator has passed the end of the collection.
##### Implements
IEnumeratorMoveNext
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | The collection was modified after the enumerator was created. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowCursor Class](T_Spotfire_Dxp_Data_DataRowCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)