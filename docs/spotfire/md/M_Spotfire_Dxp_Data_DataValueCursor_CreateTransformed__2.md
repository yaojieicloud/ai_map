# DataValueCursorCreateTransformedTOutput, TInput Method

| DataValueCursorCreateTransformedTOutput, TInput Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a transforming value cursor for a given column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataValueCursor<TOutput> CreateTransformed<TOutput, TInput>( IDataColumn column, DataValueTransform<TInput, TOutput> transform )
```

##### Parameters
columnType:[Spotfire.Dxp.DataIDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)The column.transformType:[Spotfire.Dxp.DataDataValueTransform](T_Spotfire_Dxp_Data_DataValueTransform_2.md)TInput,TOutputThe value transform.
##### Type Parameters
TOutputThe desired output value type.TInputThe actual value type.
##### Return Value
Type:[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor_1.md)TOutputA value cursor.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)