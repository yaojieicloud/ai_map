# WorkItemTag Property

| WorkItemTag Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a tag object. The tag object can be used to associate 

            information with the work item.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Object Tag { get; set; }
```

##### Property Value
Type:ObjectThe tag object. Must be set before the work item is added to the dispatcher.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the property is set after the work item has been added to the dispatcher. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)