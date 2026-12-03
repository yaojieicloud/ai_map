# TextDataReaderSettingsCommentPrefix Property

| TextDataReaderSettingsCommentPrefix Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the string describing how a commented line starts.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string CommentPrefix { get; set; }
```

##### Property Value
Type:StringThe string describing how a commented line starts.
## Remarks

---
If this is left empty, the parser will not look for comments at all.

            Example:

            //comment line

            name,name2,name3

            1,2,3

            4,5,6

            //another comment line.

            7,8,9

            

            Here "//" will be good to set as CommentPrefix.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)