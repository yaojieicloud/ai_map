# TextDataReaderSettingsCommentPrefix Property

| TextDataReaderSettingsCommentPrefix Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the string describing how a commented line starts.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)