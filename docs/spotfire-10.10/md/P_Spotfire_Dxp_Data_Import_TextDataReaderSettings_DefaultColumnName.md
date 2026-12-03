# TextDataReaderSettingsDefaultColumnName Property

| TextDataReaderSettingsDefaultColumnName Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the default column name. Add a "{0}" to get a 1-based index

            applied to the column name.

            If no "{0}" is added, one will be automatically appended to the end.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string DefaultColumnName { get; set; }
```

##### Property Value
Type:StringThe default column name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | This exception is thrown if the settings object is read only. |

## Remarks

---
This string may not include any strings like 

            "{<any characters>}", other than "{0}".
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)