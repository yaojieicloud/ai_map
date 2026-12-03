# CrossTablePlotExportText Method

| CrossTablePlotExportText Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Exports the content of the cross table as tab separated text.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)