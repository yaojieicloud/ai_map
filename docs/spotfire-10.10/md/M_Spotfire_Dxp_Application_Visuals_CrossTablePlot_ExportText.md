# CrossTablePlotExportText Method

| CrossTablePlotExportText Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Exports the content of the cross table as tab separated text.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void ExportText( TextWriter writer )
```

##### Parameters
writerType:System.IOTextWriterThe text writer.
## Remarks

---
Each cell value is formatted as displayed on screen, and the cells values are tab separated.

            Each row is terminated by a carriage return, line feed sequence (\r\n).
Cell text that contain quotes, tabs or newlines are escaped. An escaped text value is surrounded by quotes and each quote inside the text is duplicated. Any carriage return (\r) or carriage return, line feed sequence (\r\n) inside the text is replaced with a line feed (\n).

For example, 22" would become "22""" and Hello\r\nWorld. would become "Hello\nWorld."

## Examples

---
Saving the content of a cross table to a text file.
```csharp
using (StreamWriter writer = new StreamWriter("C:\\data.txt")) { crossTable.ExportText(writer); }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)