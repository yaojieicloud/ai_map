# WorkItemTag Property

| WorkItemTag Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a tag object. The tag object can be used to associate 

            information with the work item.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)