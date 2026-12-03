# DataRowCursorMoveNext Method

| DataRowCursorMoveNext Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Advances the enumerator to the next element of the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowCursor Class](T_Spotfire_Dxp_Data_DataRowCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)