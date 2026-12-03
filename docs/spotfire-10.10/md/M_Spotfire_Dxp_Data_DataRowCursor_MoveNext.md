# DataRowCursorMoveNext Method

| DataRowCursorMoveNext Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Advances the enumerator to the next element of the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool MoveNext()
```

##### Return Value
Type:Booleantrue if the enumerator was successfully advanced to the next element; false if the enumerator has passed the end of the collection.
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowCursor Class](T_Spotfire_Dxp_Data_DataRowCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)