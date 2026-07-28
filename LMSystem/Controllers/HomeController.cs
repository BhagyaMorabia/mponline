using Microsoft.AspNetCore.Mvc;

namespace LMSystem.Controllers
{
    public class HomeController : Controller
    {
        public IActionResult Index()
        {
            return RedirectToAction("Index", "Dashboard");
        }

        public IActionResult AboutUs()
        {
            return View();
        }

        public IActionResult ContactDetails()
        {
            return View();
        }
    }
}
